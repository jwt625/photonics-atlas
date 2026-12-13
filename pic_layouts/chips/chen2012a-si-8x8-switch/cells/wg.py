"""Waveguide centre lines and route cells.

Centre lines are built in um by a small turtle (`Pen`): straight runs and partial Euler bends (cells/euler.py,
p = 0.5), joined tangent-continuously; one S-bend per lateral offset (euler.sbend).

A route cell is one WG polygon (flat ends) with ports o1 (start) and o2 (end) facing outwards at the exact start /
end headings, and `info.min_bend_radius` = the smallest radius of its bends (the bend check reads it). The rib guides
(0.5 um, fully etched: no other layer) carry only WG; the 6 um ridges of the crossover network also carry their slab
band on SHALLOW_ETCH (`slab` um each side, flat at the cell ends, where the next cell continues it). Cells are cached
by name (the ridge segments between two crossings of one length are one cell); a second request under a known name
must carry the same geometry, else it raises.
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, layer, path_polygon, region

_CACHE: dict[str, gf.Component] = {}
_SIG: dict[str, tuple] = {}


class Pen:
    """Turtle in um: position, heading (deg), points so far, smallest bend radius drawn."""

    def __init__(self, x: float, y: float, heading: float) -> None:
        self.pts: list[np.ndarray] = [np.array([float(x), float(y)])]
        self.h = float(heading)
        self.rmin = math.inf

    @property
    def xy(self) -> np.ndarray:
        return self.pts[-1]

    def _add(self, local: np.ndarray) -> None:
        c, s = math.cos(math.radians(self.h)), math.sin(math.radians(self.h))
        R = np.array([[c, -s], [s, c]])
        P = self.xy + local[1:] @ R.T
        self.pts.extend(list(P))

    def straight(self, length: float) -> Pen:
        if length < -1e-9:
            raise ValueError(f"negative straight {length:.4f} um")
        if length > 1e-9:
            self._add(np.array([[0.0, 0.0], [length, 0.0]]))
        return self

    def euler(self, angle: float, radius: float, p: float = euler.P_EULER, step_deg: float = euler.STEP_DEG) -> Pen:
        """Euler bend turning `angle` deg (positive = left / CCW), minimum radius `radius`."""
        self._add(euler.points(radius, angle, p, step_deg))
        self.h += angle
        self.rmin = min(self.rmin, radius)
        return self

    def sbend(self, run: float, rise: float) -> Pen:
        """One S-bend (two opposite Euler bends, curvature-continuous) over `run` along the heading and `rise` to
        its left (negative: right)."""
        if abs(rise) < 1e-9:
            return self.straight(run)
        pts, R, _ = euler.sbend(run, rise)
        self._add(pts)
        self.rmin = min(self.rmin, R)
        return self

    def array(self) -> np.ndarray:
        P = np.vstack(self.pts)
        keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-9]
        return P[keep]


def route(
    name: str,
    pts: np.ndarray,
    h0: float,
    h1: float,
    rmin: float = math.inf,
    width: float = 0.5,
    slab: float = 0.0,
) -> gf.Component:
    """Route cell `name` along centre line pts (um); h0 / h1 = travel heading (deg) at start / end; constant `width`;
    `slab` > 0: shallow-etch band of that width beside the core on SHALLOW_ETCH (ridge guides)."""
    P = np.asarray(pts, float)
    sig = (P.round(4).tobytes(), round(float(h0), 6), round(float(h1), 6), rmin, width, slab)
    if name in _CACHE:
        if _SIG[name] != sig:
            raise ValueError(f"route cell {name!r} requested again with a different geometry")
        return _CACHE[name]
    c = gf.Component(name=name)
    core = region([path_polygon([tuple(p) for p in P], width)])
    add_region(c, core, "WG")
    if slab > 0:
        band = region([path_polygon([tuple(p) for p in P], width + 2 * slab)])
        add_region(c, band - core, "SHALLOW_ETCH")
    for pn, q, ori in (("o1", P[0], h0 + 180.0), ("o2", P[-1], h1)):
        c.add_port(
            pn,
            center=(round(float(q[0]), 3), round(float(q[1]), 3)),
            width=round(width, 3),
            orientation=round(ori % 360, 6),
            layer=layer("WG"),
        )
    if math.isfinite(rmin):
        c.info["min_bend_radius"] = round(float(rmin), 4)
    _CACHE[name] = c
    _SIG[name] = sig
    return c


def arc_length(P: np.ndarray) -> np.ndarray:
    return np.r_[0.0, np.cumsum(np.hypot(*np.diff(np.asarray(P, float), axis=0).T))]


def var_width_polygon(P: np.ndarray, widths: Sequence[float]) -> list[tuple[float, float]]:
    """Outline of centre line P (one width per vertex), sides offset along the mitred vertex normals."""
    P = np.asarray(P, float)
    W = np.asarray(widths, float)
    d = np.diff(P, axis=0)
    u = d / np.hypot(*d.T)[:, None]
    nseg = np.column_stack([-u[:, 1], u[:, 0]])
    n = np.vstack([nseg[:1], nseg[:-1] + nseg[1:], nseg[-1:]])
    n /= np.hypot(*n.T)[:, None]
    cosh = np.r_[1.0, (n[1:-1] * nseg[1:]).sum(1), 1.0]
    off = n * (W / 2 / cosh)[:, None]
    L, R = P + off, P - off
    return [tuple(q) for q in np.vstack([L, R[::-1]])]


def snap(P: np.ndarray, end: Sequence[float]) -> np.ndarray:
    """Move the last point exactly onto `end` (on the 1 nm grid; the turtle's float residue is sub-nm); raise when it is
    off by half a grid step or more."""
    P = np.asarray(P, float).copy()
    if any(abs(float(e) * 1000.0 - round(float(e) * 1000.0)) > 1e-6 for e in end):
        raise ValueError(f"snap target {tuple(end)} is off the 1 nm grid")
    d = float(np.hypot(*(P[-1] - np.asarray(end, float))))
    if d > 5e-4:  # half the 1 nm grid: the target is on the grid, the turtle's residue must round onto it
        raise ValueError(f"centre line ends {d * 1000:.2f} nm from its target {tuple(end)}")
    P[-1] = end
    return P


def clear_cache() -> None:
    _CACHE.clear()
    _SIG.clear()
