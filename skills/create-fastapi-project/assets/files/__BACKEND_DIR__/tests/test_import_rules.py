"""Import rules from docs/rules.md and docs/backend/structure.md. Each rule is its own test.

The checks use Python's ast module to read the imports in each file. They do not import the code.
Imports inside functions count. Relative imports are ignored.
Imports under "if TYPE_CHECKING:" are ignored: they never run, so they cannot create an import cycle.
"from X import a" counts as an import of "X.a", so "from apps import invoices" is seen as "apps.invoices".
"""

import ast
from collections.abc import Callable, Iterable, Iterator
from pathlib import Path

import pytest

BACKEND = Path(__file__).resolve().parents[1]
APPS = BACKEND / "apps"
CORE = BACKEND / "core"
CONFIG = BACKEND / "config"

# Entry points are run as commands and never imported, so they may import every app without creating a cycle.
ENTRY_POINTS: set[str] = set()
# [entry-points]


def _files(root: Path) -> Iterator[Path]:
    """Yield every Python file under root, in a stable order."""
    yield from sorted(root.rglob("*.py"))


def _is_type_checking(test: ast.expr) -> bool:
    """Return True for the condition of "if TYPE_CHECKING:" or "if typing.TYPE_CHECKING:"."""
    return (isinstance(test, ast.Name) and test.id == "TYPE_CHECKING") or (
        isinstance(test, ast.Attribute) and test.attr == "TYPE_CHECKING"
    )


def _imports(path: Path) -> set[str]:
    """Return the absolute module names that a file imports at runtime."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    modules: set[str] = set()
    type_checking_only: set[int] = set()
    # ast.walk visits a parent before its children, so the ids are collected before the imports are reached.
    for node in ast.walk(tree):
        if isinstance(node, ast.If) and _is_type_checking(node.test):
            type_checking_only.update(id(child) for stmt in node.body for child in ast.walk(stmt))
        if id(node) in type_checking_only:
            continue
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules.update(f"{node.module}.{alias.name}" for alias in node.names if alias.name != "*")
            if any(alias.name == "*" for alias in node.names):
                modules.add(node.module)
    return modules


def _top(module: str) -> str:
    """Return the top-level package of a module name: 'apps.invoices.models' -> 'apps'."""
    return module.split(".")[0]


def _under(module: str, prefix: str) -> bool:
    """Return True if module is prefix or a submodule of prefix."""
    return module == prefix or module.startswith(prefix + ".")


def _module_name(path: Path) -> str:
    """Return the dotted module name of a file: backend/apps/invoices/models.py -> 'apps.invoices.models'."""
    return ".".join(path.relative_to(BACKEND).with_suffix("").parts)


def _is_entry_point(path: Path) -> bool:
    return _module_name(path) in ENTRY_POINTS


def _app_folder(path: Path) -> str | None:
    """Return the app name for a file under apps/, or None for apps/__init__.py."""
    parts = path.relative_to(APPS).parts
    return parts[0] if len(parts) > 1 else None


def _find(files: Iterable[Path], is_forbidden: Callable[[str], bool]) -> list[str]:
    """Return one line per forbidden import, in the form 'file imports module'."""
    found: list[str] = []
    for path in files:
        for module in sorted(_imports(path)):
            if is_forbidden(module):
                found.append(f"{path.relative_to(BACKEND)} imports {module}")
    return found


def _app_graph() -> dict[str, set[str]]:
    """Map each app to the other apps it imports."""
    graph: dict[str, set[str]] = {}
    for path in _files(APPS):
        app = _app_folder(path)
        if app is None or _is_entry_point(path):
            continue
        graph.setdefault(app, set())
        for module in _imports(path):
            if _under(module, "apps") and module != "apps":
                target = module.split(".")[1]
                if target != app:
                    graph[app].add(target)
    return graph


def _find_cycle(graph: dict[str, set[str]]) -> list[str] | None:
    """Return one cycle as a list of app names, starting and ending at the same app, or None."""
    path: list[str] = []
    done: set[str] = set()

    def visit(node: str) -> list[str] | None:
        if node in path:
            return path[path.index(node) :] + [node]
        if node in done:
            return None
        path.append(node)
        for nxt in sorted(graph.get(node, set())):
            cycle = visit(nxt)
            if cycle is not None:
                return cycle
        path.pop()
        done.add(node)
        return None

    for node in sorted(graph):
        cycle = visit(node)
        if cycle is not None:
            return cycle
    return None


def test_core_imports_nothing_from_apps() -> None:
    violations = _find(_files(CORE), lambda m: _top(m) == "apps")
    assert not violations, "\n".join(violations)


def test_apps_import_only_settings_from_config() -> None:
    # config composes the apps, so an app importing it would create a cycle. config.settings imports no app.
    app_files = [p for p in _files(APPS) if not _is_entry_point(p)]
    violations = _find(app_files, lambda m: _top(m) == "config" and not _under(m, "config.settings"))
    assert not violations, "\n".join(violations)


def test_entry_points_are_not_imported() -> None:
    files = [*_files(APPS), *_files(CORE), *_files(CONFIG)]
    violations = _find(files, lambda m: any(_under(m, entry_point) for entry_point in ENTRY_POINTS))
    assert not violations, "\n".join(violations)


def test_no_import_cycles_between_apps() -> None:
    cycle = _find_cycle(_app_graph())
    if cycle is not None:
        pytest.fail("import cycle between apps: " + " -> ".join(cycle))


# [rules]
