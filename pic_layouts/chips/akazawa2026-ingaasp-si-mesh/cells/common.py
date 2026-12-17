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


def _corner_cut(p: kdb.Polygon) -> kdb.Box:
    """Box whose one corner lies in the first hole of p and whose two sides from there out of p have the least length
    on p: p split along that box has the hole open with the shortest seams (positions tried: 7 x 5 per hole)."""
    h = kdb.Polygon(list(p.each_point_hole(0))).bbox()
    b, r = p.bbox().enlarged(1, 1), kdb.Region(p)

    def on_p(box: kdb.Box) -> int:
        return (r & kdb.Region(box)).area()

    best: tuple[int, kdb.Box] | None = None
    for i in range(1, 8):
        x = h.left + h.width() * i // 8
        up, down = on_p(kdb.Box(x, h.bottom, x + 2, b.top)), on_p(kdb.Box(x, b.bottom, x + 2, h.top))
        for j in range(1, 6):
            y = h.bottom + h.height() * j // 6
            left, right = on_p(kdb.Box(b.left, y, x, y + 2)), on_p(kdb.Box(x, y, b.right, y + 2))
            for n, box in (
                (up + left, kdb.Box(b.left, y, x, b.top)),
                (up + right, kdb.Box(x, y, b.right, b.top)),
                (down + left, kdb.Box(b.left, b.bottom, x, y)),
                (down + right, kdb.Box(x, b.bottom, b.right, y)),
            ):
                if best is None or n < best[0]:
                    best = (n, box)
    assert best is not None
    return best[1]


def cut_at(r: kdb.Region, xs: Sequence[int]) -> kdb.Region:
    """r with every hole opened by a vertical cut at the x (dbu) of the list nearest to the hole's centre, where one
    passes through the hole, else by the corner cut with the shortest seams. Pieces abut: the merged area is
    unchanged."""
    out = kdb.Region()
    out.merged_semantics = False
    work = list(r.merged(True, 0).each())
    while work:
        for p in kdb.Region(work.pop()).merged(True, 0).each():
            if p.holes() == 0:
                out.insert(p)
                continue
            b, box = p.bbox().enlarged(1, 1), None
            for k in range(p.holes()):
                h = kdb.Polygon(list(p.each_point_hole(k))).bbox()
                near = [x for x in xs if h.left < x < h.right]
                if near:
                    box = kdb.Box(b.left, b.bottom, min(near, key=lambda x, h=h: abs(x - h.center().x)), b.top)
                    break
            one = kdb.Region(box or _corner_cut(p))
            work.extend((kdb.Region(p) & one).each())
            work.extend((kdb.Region(p) - one).each())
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
