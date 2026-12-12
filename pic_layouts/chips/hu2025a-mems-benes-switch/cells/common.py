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


def hole_free(r: kdb.Region) -> kdb.Region:
    """The same area as polygons without holes: each polygon with a hole is cut by a vertical line through its first
    hole's centre until none is left. GDSII stores a hole as a keyhole (cut line) outline, which some viewers fill in
    whole (gdsjam drew the keyholed trench ring of every crossing as a solid patch over its core); cut pieces abut,
    so the merged area is unchanged. Lobes touching at one corner are kept as separate polygons (a hull visiting a
    point twice reads as a keyhole too)."""
    out = kdb.Region()
    work = list(r.merged(True, 0).each())  # min coherence: lobes touching at a corner stay separate polygons
    while work:
        # boolean results may come back as keyholed outlines (holes() == 0 with cut lines): merging the single
        # polygon again restores its holes
        for p in kdb.Region(work.pop()).merged(True, 0).each():
            if p.holes() == 0:
                out.insert(p)
                continue
            b = p.bbox().enlarged(1, 1)
            xc = kdb.Polygon(list(p.each_point_hole(0))).bbox().center().x
            for box in (kdb.Box(b.left, b.bottom, xc, b.top), kdb.Box(xc, b.bottom, b.right, b.top)):
                work.extend((kdb.Region(p) & kdb.Region(box)).each())
    return out


def add_region(c: gf.Component, r: kdb.Region, layer_name: str, minus: kdb.Region | None = None) -> None:
    """Insert r on the named layer as hole-free polygons (see hole_free). minus: a region subtracted again from each
    cut piece (a cut through a diagonal edge rounds its new vertex to the grid, which can step over that edge)."""
    pieces = hole_free(r)
    if minus is not None:
        out = kdb.Region()
        for q in pieces.each():
            out.insert(hole_free(kdb.Region(q) - minus))  # booleans may return keyholed outlines: cut again
        pieces = out
    c.shapes(c.kcl.layer(*layer(layer_name))).insert(pieces)


def path_polygon(pts: Sequence[tuple[float, float]], width: float) -> list[tuple[float, float]]:
    """Polygon of a centreline polyline extruded to a constant width (flat ends)."""
    dp = kdb.DPath([kdb.DPoint(float(x), float(y)) for x, y in pts], float(width), 0.0, 0.0)
    poly = dp.polygon()
    return [(pt.x, pt.y) for pt in poly.each_point_hull()]


def band_margins() -> tuple[float, float]:
    """(inner, outer) offsets (um) from a rib guide's core edge of the unetched silicon band beside its trenches
    (SI_UNETCHED, Fig. 4d: the light band between each purple trench and the gold). The ground opening is
    xsection.ground_opening_margin (4.85 um) and the trench xsection.ridge_trench_width (2.9 um); the band reaches
    0.04 um under the trench and 0.08 um under the gold (both drawn above it in (layer, datatype) order), so the
    20 nm smoothing of the band and of the gold edge never leaves a gap."""
    x = params("xsection")
    return float(x["ridge_trench_width"]) - 0.04, float(x["ground_opening_margin"]) + 0.08


def add_band(c: gf.Component, band: kdb.Region) -> None:
    """Insert a rib guide's unetched band on SI_UNETCHED, its outline smoothed within 20 nm (vertex count)."""
    add_region(c, band.merged().smoothed(round(0.02 / gf.kcl.dbu), True), "SI_UNETCHED")

