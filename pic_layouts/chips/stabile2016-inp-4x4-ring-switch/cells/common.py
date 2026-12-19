"""Shared helpers for the unit cells: chip config access, polygon merging on one layer (hole-free), centre-line
extrusion, whispering-gallery bend outlines."""

from __future__ import annotations

import math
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


def box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def region(polys: Iterable[Sequence[tuple[float, float]]]) -> kdb.Region:
    """Merged region (dbu) of polygons given in um."""
    r = kdb.Region()
    for p in polys:
        r.insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in p]).to_itype(gf.kcl.dbu))
    r.merge()
    return r


def hole_free(r: kdb.Region) -> kdb.Region:
    """The same area as polygons without holes: each polygon with a hole is cut by a vertical line through its first
    hole's centre until none is left (GDSII stores a hole as a keyhole outline, which some viewers fill in whole); the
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


def path_polygon(pts: Sequence[Sequence[float]], width: float) -> list[tuple[float, float]]:
    """Polygon of a centre-line polyline extruded to a constant width (flat ends)."""
    dp = kdb.DPath([kdb.DPoint(float(x), float(y)) for x, y in pts], float(width), 0.0, 0.0)
    return [(pt.x, pt.y) for pt in dp.polygon().each_point_hull()]


def wgm_bend(centre: Sequence[float], a0_deg: float, sweep_deg: float, n: int = 0) -> list[tuple[float, float]]:
    """Outline of a whispering-gallery bend about `centre`, from angle a0 over `sweep` degrees (sign = direction): the
    outer wall at R + w/2, the inner wall at R - w/2 - (apex - w) sin^2(pi phi / Phi), so the guide is w wide at both
    ends (the centre line at R) and apex wide in the middle [paper: p.1 20 um radius] [measured: Fig. 1(b) apex]."""
    p, w = params("wgm"), float(params("waveguide")["width_um"])
    R, apex = float(p["radius_um"]), float(p["apex_width_um"])
    n = n or max(16, int(abs(sweep_deg) / 1.0))
    t = np.linspace(0.0, 1.0, n + 1)
    a = np.radians(a0_deg + sweep_deg * t)
    ro = R + w / 2
    ri = R - w / 2 - (apex - w) * np.sin(np.pi * t) ** 2
    cx, cy = float(centre[0]), float(centre[1])
    outer = [(cx + ro * math.cos(v), cy + ro * math.sin(v)) for v in a]
    inner = [(cx + r * math.cos(v), cy + r * math.sin(v)) for v, r in zip(a[::-1], ri[::-1], strict=True)]
    return outer + inner


def deep_window(centre: Sequence[float], a0_deg: float, sweep_deg: float) -> list[tuple[float, float]]:
    """Annular sector of the deep-etch window about a bend centre [measured: Fig. 1(c)]."""
    p = params("wgm")
    r0, r1 = float(p["deep_r_in_um"]), float(p["deep_r_out_um"])
    n = max(16, int(abs(sweep_deg) / 1.0))
    a = np.radians(a0_deg + sweep_deg * np.linspace(0.0, 1.0, n + 1))
    cx, cy = float(centre[0]), float(centre[1])
    return [(cx + r1 * math.cos(v), cy + r1 * math.sin(v)) for v in a] + \
           [(cx + r0 * math.cos(v), cy + r0 * math.sin(v)) for v in a[::-1]]


def snap(p) -> np.ndarray:
    return np.round(np.asarray(p, float), 3)
