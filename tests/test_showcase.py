"""Showcase table rules (DevLog-005 D105): template must exist and serve the component's class."""

from __future__ import annotations

from pathlib import Path

import pytest

from photonics_atlas.csvio import read_csv
from photonics_atlas.paths import ROOT
from photonics_atlas.schema import columns, load_layouts

from .conftest import Checked, check_all, clone_tree

Base = tuple[Path, Checked]


@pytest.fixture(scope="module")
def base(tmp_path_factory: pytest.TempPathFactory) -> Base:
    """Copy of registry, crosswalk and components, read and cell-checked once (shared read-only)."""
    root = tmp_path_factory.mktemp("showcase")
    for d in ("data/registry", "data/crosswalk", "data/components"):
        clone_tree(ROOT / d, root / d)
    return root, check_all(root)


def _with_row(base: Base, **row: str) -> list[str]:
    """validate() of the copy with one showcase row appended (the table replaced in memory)."""
    root, checked = base
    rows = [dict(r) for r in checked.checks["component_showcase"].rows]
    rows.append({c: row.get(c, "") for c in columns("component_showcase")})
    return [e for e in checked.report(root, {"component_showcase": rows}).errors if e.startswith("component_showcase")]


def _component(cls: str) -> str:
    return next(
        r["component_id"] for r in read_csv(ROOT / "data" / "components" / "components.csv") if r["class"] == cls
    )


BASE = {"role": "typical", "criterion": "test", "rationale": "test", "selected_on": "2026-10-20"}


def test_templates_reference_registry_parameters() -> None:
    from photonics_atlas.schema import load_parameters

    params = load_parameters()["parameters"]
    for tid, t in load_layouts()["templates"].items():
        names = [p for view in ("top", "xsec") for k in ("required", "optional") for p in t[view][k]]
        assert all(p in params for p in names), tid
        assert t["primary"]["parameter"] in params, tid
        for cls, prim in (t.get("primary_by_class") or {}).items():
            assert cls in t["applies_to"], (tid, cls)
            assert prim["parameter"] in params, (tid, cls)


def test_valid_row_passes(base: Base) -> None:
    assert _with_row(base, component_id=_component("splitter.mmi"), template="mmi", **BASE) == []


def test_unknown_template(base: Base) -> None:
    errs = _with_row(base, component_id=_component("splitter.mmi"), template="no_such_template", **BASE)
    assert any("unknown template" in e for e in errs)


def test_class_not_served(base: Base) -> None:
    errs = _with_row(base, component_id=_component("resonator.ring"), template="mmi", **BASE)
    assert any("not served by template" in e for e in errs)


def test_bad_role(base: Base) -> None:
    errs = _with_row(base, component_id=_component("splitter.mmi"), template="mmi", **{**BASE, "role": "best"})
    assert any("role" in e for e in errs)
