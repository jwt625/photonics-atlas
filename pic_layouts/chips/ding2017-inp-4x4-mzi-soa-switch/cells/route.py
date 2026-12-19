"""Waveguide routes: a polyline through placed corners with a bend at every corner (cells/euler.py: Euler p = 0.5, or
circular arcs where the paper names circular bends), plus Euler S-bends over whole offset runs, extruded to the guide
width (config/cells.yaml waveguide).

Cell info `min_bend_radius` = the smallest radius drawn (read by the bend check). Ports: o1 at the start (facing back
along the route), o2 at the end (facing forward).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, layer, params, path_polygon, region


def wg() -> dict:
    return params("waveguide")


def corners(pts, r: float, circular: bool = False) -> tuple[np.ndarray, float]:
    """Smoothed centre line of a polyline (one radius for every corner); raises when a corner does not fit at r."""
    pts = np.asarray(pts, float)
    if len(pts) <= 2:
        return pts, math.inf
    n = len(pts) - 2
    C, used = euler.fit_radii(pts, [r] * n, 0.999 * r, ps=[0.0] * n if circular else None)
    return C, min(used)


def sbend(p, q) -> tuple[np.ndarray, float]:
    """One Euler S-bend from p to q, both ends horizontal (q east or west of p)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    run = q[0] - p[0]
    sgn = 1.0 if run > 0 else -1.0
    if abs(q[1] - p[1]) < 5e-4:
        return np.array([p, q]), math.inf
    loc, R = euler.sbend(abs(run), (q[1] - p[1]) * 1.0)
    out = np.column_stack([p[0] + sgn * loc[:, 0], p[1] + loc[:, 1]])
    out[0], out[-1] = p, q
    floor = float(wg()["sbend_floor_um"])
    if R < floor:
        raise ValueError(f"S-bend from {p.round(2).tolist()} to {q.round(2).tolist()} needs radius {R:.1f} um < floor {floor}")
    return out, R


def join(*parts) -> np.ndarray:
    """Concatenate centre-line pieces that share end points."""
    out = [np.asarray(parts[0], float)]
    for p in parts[1:]:
        p = np.asarray(p, float)
        if np.hypot(*(p[0] - out[-1][-1])) > 1e-6:
            raise ValueError(f"pieces do not meet: {out[-1][-1]} vs {p[0]}")
        out.append(p[1:])
    return np.vstack(out)


def length(C) -> float:
    return float(np.hypot(*np.diff(np.asarray(C, float), axis=0).T).sum())


def route_cell(name: str, C, min_radius: float) -> gf.Component:
    """Route cell from a centre line C (um, absolute)."""
    w = float(wg()["width_um"])
    C = np.asarray(C, float)
    c = gf.Component(name=name)
    h0 = math.degrees(math.atan2(*(C[1] - C[0])[::-1]))
    h1 = math.degrees(math.atan2(*(C[-1] - C[-2])[::-1]))
    add_region(c, region([path_polygon(C, w)]), "WG")
    c.add_port("o1", center=tuple(C[0]), width=w, orientation=round((h0 + 180) % 360, 6), layer=layer("WG"))
    c.add_port("o2", center=tuple(C[-1]), width=w, orientation=round(h1 % 360, 6), layer=layer("WG"))
    if math.isfinite(min_radius):
        c.info["min_bend_radius"] = round(float(min_radius), 3)
    c.info["length_um"] = round(length(C), 3)
    return c
