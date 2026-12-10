"""Shared helpers for the unit cells: chip config access and polygon merging on one layer."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Any

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg


def params(section: str) -> dict[str, Any]:
    """config/cells.yaml section of the active chip (raises when missing; no fallback)."""
    d = chipcfg.active().load("cells.yaml")
    if section not in d:
        raise KeyError(f"cells.yaml: section {section!r} missing")
    return dict(d[section])


def layer(name: str) -> tuple[int, int]:
    return chipcfg.layer(name)


def region(polys: Iterable[Sequence[tuple[float, float]]]) -> kdb.Region:
    """Merged region (dbu) of polygons given in um."""
    r = kdb.Region()
    for p in polys:
        r.insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in p]).to_itype(gf.kcl.dbu))
    r.merge()
    return r


def add_region(c: gf.Component, r: kdb.Region, layer_name: str) -> None:
    c.shapes(c.kcl.layer(*layer(layer_name))).insert(r)


def path_polygon(pts: Sequence[tuple[float, float]], width: float) -> list[tuple[float, float]]:
    """Polygon of a centreline polyline extruded to a constant width (flat ends)."""
    dp = kdb.DPath([kdb.DPoint(float(x), float(y)) for x, y in pts], float(width), 0.0, 0.0)
    poly = dp.polygon()
    return [(pt.x, pt.y) for pt in poly.each_point_hull()]
