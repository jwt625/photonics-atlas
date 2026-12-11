"""Waveguide centre lines and route cells.

Centre lines are built in um from three primitives and joined tangent-continuously:
  corners(pts, R)   Manhattan polyline with a circular arc of radius R at every interior corner. The picture's
                    corners are circular (circle fit R 34.57 px = 100 um, rms 0.15 px; an Euler corner of minimum
                    radius 100 um would need a 49 px tangent where the picture shows 35 px), so they are drawn as
                    measured (skill exception: a bend shape measured on the source is drawn as measured).
  sbend(a, b)       one curvature-continuous S-bend between two horizontal end points (two opposite partial Euler
                    bends, p = 0.5, no straight; cells/euler.py), used for every lateral offset (MMI fan-outs, row
                    jogs).
  join([...])       concatenation of pieces whose ends meet.

A route cell is one WG polygon (constant width, flat ends) with ports o1 (start) and o2 (end) facing outwards, and
`info.min_bend_radius` = the smallest radius of its corners and S-bends (the bend check reads it).
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, layer, params, path_polygon, region

_CACHE: dict[str, gf.Component] = {}


def corners(pts: Sequence[Sequence[float]], radius: float) -> np.ndarray:
    pts = np.asarray(pts, float)
    if len(pts) < 3:
        return pts
    xs = params("xsection")
    p = {"circular": 0.0, "euler": 0.5}[str(xs["corner"])]  # cells.yaml xsection.corner
    return euler.smooth(pts, [radius] * (len(pts) - 2), step_deg=float(xs["step_deg"]), p=p)


def sbend(a: Sequence[float], b: Sequence[float]) -> tuple[np.ndarray, float]:
    """S-bend from a to b (both horizontal ends, travelling from a towards b in x); returns (points, min radius)."""
    ax, ay = float(a[0]), float(a[1])
    bx, by = float(b[0]), float(b[1])
    run, rise = abs(bx - ax), by - ay
    if abs(rise) < 1e-6:
        return np.array([[ax, ay], [bx, by]]), math.inf
    pts, rmin, _ = euler.sbend(run, rise)
    pts = pts.copy()
    if bx < ax:
        pts[:, 0] *= -1
    pts[:, 0] += ax
    pts[:, 1] += ay
    pts[-1] = (bx, by)
    return pts, float(rmin)


def join(pieces: Sequence[np.ndarray]) -> np.ndarray:
    out = [np.asarray(pieces[0], float)]
    for p in pieces[1:]:
        p = np.asarray(p, float)
        if np.hypot(*(p[0] - out[-1][-1])) > 1e-6:
            raise ValueError(f"pieces do not meet: {out[-1][-1]} vs {p[0]}")
        out.append(p[1:])
    P = np.vstack(out)
    keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-9]
    return P[keep]


def arclength(P: np.ndarray) -> np.ndarray:
    return np.r_[0.0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]


def cut(P: np.ndarray, s0: float, s1: float) -> np.ndarray:
    """Sub-polyline of P between arc lengths s0 < s1 (end points interpolated)."""
    s = arclength(P)

    def at(v: float) -> np.ndarray:
        return np.array([np.interp(v, s, P[:, 0]), np.interp(v, s, P[:, 1])])

    inner = P[(s > s0 + 1e-9) & (s < s1 - 1e-9)]
    return np.vstack([at(s0), inner, at(s1)])


def _heading(a: np.ndarray, b: np.ndarray) -> float:
    """Heading a -> b in degrees; snapped to the axis within 0.5 deg (the end segments of an S-bend or arc are
    tangent to the axis; their first chord deviates by half a sampling step)."""
    h = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 360
    k = round(h / 90.0) * 90.0
    return (k % 360) if abs(h - k) < 0.5 else h


def route(name: str, pts: np.ndarray, rmin: float = math.inf, width: float | None = None) -> gf.Component:
    """Route cell `name` (unique) along centre line pts (um)."""
    if name in _CACHE:
        return _CACHE[name]
    w = float(width if width is not None else params("xsection")["wg_width"])
    P = np.asarray(pts, float)
    c = gf.Component(name=name)
    add_region(c, region([path_polygon([tuple(p) for p in P], w)]), "WG")
    h0 = _heading(P[1], P[0])
    h1 = _heading(P[-2], P[-1])
    c.add_port("o1", center=tuple(P[0]), width=w, orientation=round(h0, 6) % 360, layer=layer("WG"))
    c.add_port("o2", center=tuple(P[-1]), width=w, orientation=round(h1, 6) % 360, layer=layer("WG"))
    if math.isfinite(rmin):
        c.info["min_bend_radius"] = round(float(rmin), 4)
    _CACHE[name] = c
    return c


def comb(name: str, lines: Sequence[np.ndarray], bar: np.ndarray, width: float | None = None) -> gf.Component:
    """Several straight lines joined at one end by a bar (the wg c5 test lines); ports o1.. at the free line ends."""
    if name in _CACHE:
        return _CACHE[name]
    w = float(width if width is not None else params("xsection")["wg_width"])
    polys = [path_polygon([tuple(p) for p in np.asarray(ln, float)], w) for ln in lines]
    polys.append(path_polygon([tuple(p) for p in np.asarray(bar, float)], w))
    c = gf.Component(name=name)
    add_region(c, region(polys), "WG")
    for k, ln in enumerate(lines, start=1):
        P = np.asarray(ln, float)
        c.add_port(
            f"o{k}", center=tuple(P[-1]), width=w, orientation=round(_heading(P[-2], P[-1]), 6) % 360, layer=layer("WG")
        )
    _CACHE[name] = c
    return c


def clear_cache() -> None:
    _CACHE.clear()
