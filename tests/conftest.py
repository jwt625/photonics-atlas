"""Tests run on the real inputs (sibling repos) and the real registry. Input-dependent tests skip when the sibling
repos are not present (e.g. a fresh clone of this repo alone)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from photonics_atlas.fsclone import clone_tree as clone_tree  # re-exported for the tests
from photonics_atlas.orgmatch import Matcher, load_matcher
from photonics_atlas.paths import ROOT, input_path
from photonics_atlas.schema import load_schema
from photonics_atlas.validate import Report, TableCheck, _country_codes, check_rules, check_table


def have_inputs() -> bool:
    return all(input_path(k).exists() for k in ("eo_atlas", "pk_atlas", "lineage", "ofc_metadata"))


needs_inputs = pytest.mark.skipif(not have_inputs(), reason="sibling input repos not present")


@pytest.fixture(scope="session")
def matcher() -> Matcher:
    """Registry + ROR matcher, loaded once per session (the ROR parse takes ~4 s). Read-only: a test that changes it
    works on its own copy."""
    return load_matcher()


@dataclass(frozen=True)
class Checked:
    """The committed tables read and cell-checked once (validate phase 1)."""

    schema: dict[str, Any]
    countries: set[str]
    checks: dict[str, TableCheck]

    def report(self, root: Path = ROOT, tables: dict[str, list[dict[str, str]]] | None = None) -> Report:
        """validate(root) with the tables in `tables` (all schema columns) replacing the committed ones; the other
        tables are not re-read. The people rules still read their files (people dir listing, queue, header batches)
        from root."""
        checks = dict(self.checks)
        for name, rows in (tables or {}).items():
            checks[name] = check_table(name, self.schema, self.countries, rows=rows)
        return check_rules(self.schema, checks, root)


def check_all(root: Path = ROOT) -> Checked:
    schema = load_schema()
    countries = _country_codes()
    return Checked(schema, countries, {name: check_table(name, schema, countries, root) for name in schema["tables"]})


@pytest.fixture(scope="session")
def real_checks() -> Checked:
    """Shared read-only: copy a table's rows before changing them."""
    return check_all()


@pytest.fixture(scope="session")
def real_report(real_checks: Checked) -> Report:
    """validate(ROOT) of the committed data, once per session (read-only)."""
    return real_checks.report()
