"""Every flow's `hmz.toml`: well formed, and each entry naming a `@flow` its module binds.

Read without importing a flow, so one check covers every flow whichever hmz it is tested
against.
"""

from __future__ import annotations

import ast
import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FLOWS = sorted(
    one.name
    for one in ROOT.iterdir()
    if one.is_dir() and (one / "__init__.py").is_file() and one.name != "tests"
)
ID = re.compile(r"[a-z][a-z0-9_-]*")


def _manifest(flow: str) -> dict:
    with (ROOT / flow / "hmz.toml").open("rb") as file:
        return tomllib.load(file)


def _module(flow: str, dotted: str) -> Path:
    """The file a module path relative to the flow's root names; `__init__` is the root."""
    base = ROOT / flow
    if dotted == "__init__":
        return base / "__init__.py"
    at = base.joinpath(*dotted.split("."))
    return at / "__init__.py" if at.is_dir() else at.with_suffix(".py")


def _flow_named(tree: ast.Module, name: str) -> bool:
    for node in tree.body:
        if (
            isinstance(node, ast.AsyncFunctionDef | ast.FunctionDef)
            and node.name == name
        ):
            return any(
                isinstance(called := getattr(one, "func", one), ast.Name)
                and called.id == "flow"
                for one in node.decorator_list
            )
    return False


def _bound_flow(flow: str, path: Path, name: str) -> bool:
    """Whether `name` in that module is a `@flow` defined there or imported from the flow."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    if _flow_named(tree, name):
        return True
    for node in tree.body:
        if not isinstance(node, ast.ImportFrom) or node.module is None or node.level:
            continue
        for alias in node.names:
            if (alias.asname or alias.name) != name:
                continue
            source = _module(flow, node.module)
            if source.is_file():
                return _bound_flow(flow, source, alias.name)
    return False


def test_every_flow_has_a_manifest() -> None:
    assert FLOWS
    for flow in FLOWS:
        assert (ROOT / flow / "hmz.toml").is_file(), flow


@pytest.mark.parametrize("flow", FLOWS)
def test_the_manifest_describes_the_flow(flow: str) -> None:
    manifest = _manifest(flow)
    assert manifest["format"] == "0"
    assert manifest["type"] == "flow"
    assert manifest["id"] == flow
    assert ID.fullmatch(manifest["id"])
    assert manifest["name"].strip()
    assert manifest["description"].strip()
    assert manifest["url"] == f"git+https://github.com/humanfia/flows#{flow}"
    assert manifest["entries"]


@pytest.mark.parametrize("flow", FLOWS)
def test_every_entry_names_a_flow(flow: str) -> None:
    for key, entry in _manifest(flow)["entries"].items():
        assert ID.fullmatch(key), key
        dotted, _, attr = entry["function"].partition(":")
        path = _module(flow, dotted)
        assert path.is_file(), entry["function"]
        assert _bound_flow(flow, path, attr), entry["function"]
        assert entry["name"].strip()
        assert entry["description"].strip()
