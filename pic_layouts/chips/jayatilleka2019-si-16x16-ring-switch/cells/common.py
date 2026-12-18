"""Shared helpers for the unit cells: chip config access and polygon merging on one layer (the pattern of the other
switch reconstructions of this project)."""

from __future__ import annotations

import math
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


def box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def circle(cx: float, cy: float, r: float, n: int = 256) -> list[tuple[float, float]]:
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def region(polys: Iterable[Sequence[tuple[float, float]]]) -> kdb.Region:
    """Merged region (dbu) of polygons given in um."""
    r = kdb.Region()
    for p in polys:
        r.insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in p]).to_itype(gf.kcl.dbu))
    r.merge()
    return r


def hole_free(r: kdb.Region) -> kdb.Region:
    """The same area as polygons without holes: each polygon with a hole is cut by a vertical line through its first
    hole's centre until none is left (GDSII stores a hole as a keyhole outline, which some viewers fill in whole);
    cut pieces abut, so the merged area is unchanged."""
    out = kdb.Region()
    work = list(r.merged(True, 0).each())
    while work:
        for p in kdb.Region(work.pop()).merged(True, 0).each():
            if p.holes() == 0:
                out.insert(p)
                continue
            b = p.bbox().enlarged(1, 1)
            xc = kdb.Polygon(list(p.each_point_hole(0))).bbox().center().x
            for bx in (kdb.Box(b.left, b.bottom, xc, b.top), kdb.Box(xc, b.bottom, b.right, b.top)):
                work.extend((kdb.Region(p) & kdb.Region(bx)).each())
    return out


def add_region(c: gf.Component, r: kdb.Region, layer_name: str) -> None:
    """Insert r on the named layer as hole-free polygons."""
    c.shapes(c.kcl.layer(*layer(layer_name))).insert(hole_free(r))


def path_polygon(pts: Sequence[tuple[float, float]], width: float) -> list[tuple[float, float]]:
    """Polygon of a centreline polyline extruded to a constant width (flat ends)."""
    dp = kdb.DPath([kdb.DPoint(float(x), float(y)) for x, y in pts], float(width), 0.0, 0.0)
    return [(pt.x, pt.y) for pt in dp.polygon().each_point_hull()]
