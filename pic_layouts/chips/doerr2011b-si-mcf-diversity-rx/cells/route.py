"""Waveguide routes: a polyline through placed corners with a partial Euler bend at every corner (cells/euler.py), or an
explicit centre line (S-bends), extruded to the 1.3 um routing width.

Width and radii: config/cells.yaml `waveguide`. Each corner gets the largest radius up to the one asked for that fits
between its neighbours (never below `min_radius_um`; guards.py fails the build when a corner is reduced). Cell info
`min_bend_radius` = the smallest radius drawn (read by the bend check). Ports: o1 at the start (facing back along the
route), o2 at the end (facing forward).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, layer, params, path_polygon, region


def wg() -> dict:
    return params("waveguide")


def snap(p) -> np.ndarray:
    """Point(s) on the 1 nm grid."""
    return np.round(np.asarray(p, float), 3)


def centreline(pts: np.ndarray, r_max: float | list[float]) -> tuple[np.ndarray, list[float]]:
    """Smoothed centre line of a polyline and the radius drawn at each corner."""
    pts = np.asarray(pts, float)
    if len(pts) <= 2:
        return pts, []
    return euler.fit_radii(pts, r_max, float(wg()["min_radius_um"]))


def sbend_points(p: np.ndarray, q: np.ndarray, heading_deg: float) -> tuple[np.ndarray, float]:
    """One Euler S-bend from p to q, both ends along heading_deg (q must lie ahead of p along the heading)."""
    a = math.radians(heading_deg)
    u = np.array([math.cos(a), math.sin(a)])
    n = np.array([-u[1], u[0]])
    d = np.asarray(q, float) - np.asarray(p, float)
    run, rise = float(d @ u), float(d @ n)
    if run <= 0:
        raise ValueError(f"S-bend end {q} is not ahead of {p} along {heading_deg} deg")
    loc, R = euler.sbend(run, rise)
    out = np.asarray(p, float) + loc[:, :1] * u + loc[:, 1:] * n
    out[0], out[-1] = p, q
    return out, R


def join(*parts: np.ndarray) -> np.ndarray:
    """Concatenate centre-line pieces that share end points."""
    out = [np.asarray(parts[0], float)]
    for p in parts[1:]:
        p = np.asarray(p, float)
        if np.hypot(*(p[0] - out[-1][-1])) > 1e-6:
            raise ValueError(f"pieces do not meet: {out[-1][-1]} vs {p[0]}")
        out.append(p[1:])
    return np.vstack(out)


def length(C: np.ndarray) -> float:
    return float(np.hypot(*np.diff(np.asarray(C, float), axis=0).T).sum())


def route_cell(name: str, C: np.ndarray, min_radius: float, width: float | None = None) -> gf.Component:
    """Route cell from a centre line C (um, absolute)."""
    w = float(width if width is not None else wg()["width_um"])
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
