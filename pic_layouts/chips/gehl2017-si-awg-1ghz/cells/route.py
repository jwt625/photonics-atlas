"""Waveguide routes: a polyline through measured waypoints with a partial Euler bend at every corner (cells/euler.py),
or an explicit centre line (S-bends), extruded to one constant width, optionally ending in a linear taper.

Waveguide width, bend radii and taper: config/cells.yaml `waveguide` ([assumed]); waypoints: config/placement.yaml
([measured]). Each corner gets the largest radius up to `r_max` that fits between its neighbours (never below the
project minimum `r_min`). Cell info `min_bend_radius` = the smallest radius drawn (read by the bend check).
Ports: o1 at the start (facing back along the route), o2 at the end (facing forward); a tapered end has no o2.
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, layer, params, path_polygon, region


def wg() -> dict:
    return params("waveguide")


def centreline(pts: np.ndarray, r_max: float | None = None, r_min: float | None = None) -> tuple[np.ndarray, float]:
    """Smoothed centre line of a polyline and its smallest bend radius (inf when straight)."""
    w = wg()
    r_max = float(r_max if r_max is not None else w["route_radius_um"])
    r_min = float(r_min if r_min is not None else w["min_radius_um"])
    pts = np.asarray(pts, float)
    if len(pts) <= 2:
        return pts, math.inf
    C, radii = euler.fit_radii(pts, r_max, r_min)
    d = np.diff(pts, axis=0)
    h = np.arctan2(d[:, 1], d[:, 0])
    turn = np.abs((np.diff(h) + np.pi) % (2 * np.pi) - np.pi)
    used = [r for r, t in zip(radii, turn, strict=True) if t > 1e-9]
    return C, (min(used) if used else math.inf)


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
    return np.asarray(p, float) + loc[:, :1] * u + loc[:, 1:] * n, R


def join(*parts: np.ndarray) -> np.ndarray:
    """Concatenate centre-line pieces that share end points."""
    out = [np.asarray(parts[0], float)]
    for p in parts[1:]:
        p = np.asarray(p, float)
        if np.hypot(*(p[0] - out[-1][-1])) > 1e-6:
            raise ValueError(f"pieces do not meet: {out[-1][-1]} vs {p[0]}")
        out.append(p[1:])
    return np.vstack(out)


def route_cell(
    name: str,
    C: np.ndarray,
    min_radius: float,
    width: float | None = None,
    end_taper: tuple[float, float] | None = None,
    overlap: tuple[float, float] = (0.0, 0.0),
) -> gf.Component:
    """Route cell from a centre line C (um, absolute). end_taper = (length, tip width): the last `length` um of C
    (straight) narrows linearly to the tip (a termination; no o2 port). overlap = (back, forward): the drawn core
    reaches that far past the first / last point (into the neighbouring cell, so an angled seam merges on the 1 nm
    grid); the ports stay on the end points."""
    w = float(width if width is not None else wg()["width_um"])
    C = np.asarray(C, float)
    P = C.copy()
    if overlap[0]:
        P[0] = C[0] - overlap[0] * (C[1] - C[0]) / np.hypot(*(C[1] - C[0]))
    if overlap[1]:
        P[-1] = C[-1] + overlap[1] * (C[-1] - C[-2]) / np.hypot(*(C[-1] - C[-2]))
    polys = []
    c = gf.Component(name=name)
    h0 = math.degrees(math.atan2(*(C[1] - C[0])[::-1]))
    h1 = math.degrees(math.atan2(*(C[-1] - C[-2])[::-1]))
    if end_taper:
        lt, tip = end_taper
        s = np.r_[0.0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]
        cut = s[-1] - lt
        if cut <= 0:
            raise ValueError(f"{name}: route shorter than its end taper")
        k = int(np.searchsorted(s, cut))
        q = C[k - 1] + (C[k] - C[k - 1]) * (cut - s[k - 1]) / (s[k] - s[k - 1])
        end = C[-1]
        body = np.vstack([C[:k], q])
        u = (end - q) / np.hypot(*(end - q))

        def off(v: np.ndarray) -> float:
            d = (v - q) / max(float(np.hypot(*(v - q))), 1e-12)
            return abs(float(u[0] * d[1] - u[1] * d[0]))

        if any(off(C[j]) > 1e-6 for j in range(k, len(C))):
            raise ValueError(f"{name}: end taper must lie on a straight end")
        n = np.array([-u[1], u[0]])
        polys.append([tuple(q + n * w / 2), tuple(end + n * tip / 2), tuple(end - n * tip / 2), tuple(q - n * w / 2)])
        polys.append(path_polygon(body, w))
    else:
        polys.append(path_polygon(P, w))
    add_region(c, region(polys), "WG")
    c.add_port("o1", center=tuple(C[0]), width=w, orientation=(h0 + 180) % 360, layer=layer("WG"))
    if not end_taper:
        c.add_port("o2", center=tuple(C[-1]), width=w, orientation=h1 % 360, layer=layer("WG"))
    if math.isfinite(min_radius):
        c.info["min_bend_radius"] = round(float(min_radius), 3)
    c.info["length_um"] = round(float(np.hypot(*np.diff(C, axis=0).T).sum()), 3)
    return c
