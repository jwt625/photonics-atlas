"""Shared helpers for the unit cells: chip config access, polygon merging on one layer, centre-line extrusion."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Any

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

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


def path_polygon(pts: Sequence[Sequence[float]], width: float) -> list[tuple[float, float]]:
    """Polygon of a centre-line polyline extruded to a constant width (flat ends)."""
    dp = kdb.DPath([kdb.DPoint(float(x), float(y)) for x, y in pts], float(width), 0.0, 0.0)
    return [(pt.x, pt.y) for pt in dp.polygon().each_point_hull()]


def box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def circle(cx: float, cy: float, r: float, n: int = 72) -> list[tuple[float, float]]:
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return [(cx + r * np.cos(t), cy + r * np.sin(t)) for t in a]


def frame(x0: float, y0: float, x1: float, y1: float, t: float) -> kdb.Region:
    """Outline of a box drawn as a thin frame of width t (marks an extent; interior withheld)."""
    return region([box(x0, y0, x1, y1)]) - region([box(x0 + t, y0 + t, x1 - t, y1 - t)])


def heading_deg(p: np.ndarray, q: np.ndarray) -> float:
    return float(np.degrees(np.arctan2(q[1] - p[1], q[0] - p[0])))
