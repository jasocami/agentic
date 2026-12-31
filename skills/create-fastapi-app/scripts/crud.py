#!/usr/bin/env python3
"""Copy a CRUD template under an app and model name. Every spelling of the names is derived here.

    crud.py ASSETS DEST APP MODEL [--plural PLURAL] [--set NAME=VALUE ...]

APP is the app, such as masterdata. MODEL is one row, such as Category or PaymentMethod.
PLURAL is for irregular plurals, written like MODEL, such as --plural People.
"""

import argparse
import re
import sys

sys.dont_write_bytecode = True  # keeps __pycache__ out of the skill folder

import kit  # noqa: E402


def words(name: str) -> list[str]:
    return [word.lower() for word in re.findall(r"[A-Z][a-z0-9]*", name)]


def plural(word: str) -> str:
    if re.search(r"[^aeiou]y$", word):
        return f"{word[:-1]}ies"
    if re.search(r"(s|x|z|ch|sh)$", word):
        return f"{word}es"
    return f"{word}s"


def names(app: str, model: str, many_model: str | None) -> dict[str, str]:
    one = words(model)
    many = words(many_model) if many_model else [*one[:-1], plural(one[-1])]
    return {
        "APP": app,
        "APP_SLUG": app.replace("_", "-"),
        "MODEL": model,
        "ONE": "_".join(one),
        "ONE_CONST": "_".join(one).upper(),
        "ONE_LABEL": " ".join(one),
        "ONE_TITLE": " ".join(one).capitalize(),
        "MANY": "_".join(many),
        "MANY_SLUG": "-".join(many),
        "MANY_LABEL": " ".join(many),
        "MANY_TITLE": " ".join(many).capitalize(),
        "MANY_PASCAL": "".join(word.capitalize() for word in many),
        "MANY_CAMEL": many[0] + "".join(word.capitalize() for word in many[1:]),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("assets")
    parser.add_argument("dest")
    parser.add_argument("app")
    parser.add_argument("model")
    parser.add_argument("--plural")
    parser.add_argument("--set", action="append", default=[], metavar="NAME=VALUE")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-z][a-z0-9_]*", args.app):
        sys.exit("APP is lowercase with underscores, such as masterdata.")
    for name in filter(None, (args.model, args.plural)):
        if not re.fullmatch(r"([A-Z][a-z0-9]*)+", name):
            sys.exit(f"{name}: write it in PascalCase, such as PaymentMethod.")

    values = [f"{key}={value}" for key, value in names(args.app, args.model, args.plural).items()]
    sys.argv = ["kit.py", args.assets, args.dest]
    for value in [*values, *args.set]:
        sys.argv += ["--set", value]
    kit.main()


if __name__ == "__main__":
    main()
