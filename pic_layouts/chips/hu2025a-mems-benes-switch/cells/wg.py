"""Waveguide centre lines and route cells.

Centre lines are built in um by a small turtle (`Pen`): straight runs, Euler bends (cells/euler.py, full Euler p = 1
in the connection shuffles, p = 0.5 in the fans) and circular arcs (the switch-cell spring waveguides, whose radii the
paper states), joined tangent-continuously.

A route cell is one WG polygon (flat ends) with ports o1 (start) and o2 (end) facing outwards at the exact start /
end headings, and `info.min_bend_radius` = the smallest radius of its bends (the bend check reads it). The width is
constant or follows a piecewise-linear profile along the arc length (`profile`: knots (s, w); the 3 um straights and
the 600 nm fan sections of Supplementary Table 2, with their tapers). Cells are cached by name (the shuffle segments
between two crossings are the same cell everywhere); a second request under a known name must carry the same
geometry, else it raises.
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_band, add_region, band_margins, layer, params, path_polygon, region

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

    def euler(self, angle: float, radius: float, p: float, step_deg: float) -> Pen:
        """Euler bend turning `angle` deg (positive = left / CCW), minimum radius `radius`."""
        self._add(euler.points(radius, angle, p, step_deg))
        self.h += angle
        self.rmin = min(self.rmin, radius)
        return self

    def arc(self, angle: float, radius: float, step_deg: float) -> Pen:
        """Circular arc turning `angle` deg (positive = left / CCW)."""
        n = max(2, math.ceil(abs(angle) / step_deg))
        t = np.radians(np.linspace(0.0, abs(angle), n + 1))
        loc = np.column_stack([radius * np.sin(t), radius * (1 - np.cos(t))])
        if angle < 0:
            loc[:, 1] *= -1
        self._add(loc)
        self.h += angle
        self.rmin = min(self.rmin, radius)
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
    width: float | None = None,
    profile: Sequence[tuple[float, float]] | None = None,
    ridge: bool = True,
) -> gf.Component:
    """Route cell `name` along centre line pts (um); h0 / h1 = travel heading (deg) at start / end; width constant
    (`width`, default xsection.wg_width) or `profile` knots (arc length um, width um), constant beyond the end knots.
    ridge: rib guide (150 nm partial etch): also draw the shallow-etched trenches beside the core (SHALLOW_ETCH,
    xsection.ridge_trench_width each side, Fig. 4b / 4d) and the unetched band beside them up to the gold
    (SI_UNETCHED, common.band_margins); False for the 0.4 um strip guides of the switch cell
    (through etch, drawn with the cell's FULL_ETCH)."""
    w = float(width if width is not None else params("xsection")["wg_width"])
    P = np.asarray(pts, float)
    knots = tuple((round(float(a), 4), round(float(b), 4)) for a, b in profile) if profile else ()
    sig = (P.round(4).tobytes(), round(float(h0), 6), round(float(h1), 6), rmin, w, knots, ridge)
    if name in _CACHE:
        if _SIG[name] != sig:
            raise ValueError(f"route cell {name!r} requested again with a different geometry")
        return _CACHE[name]
    c = gf.Component(name=name)
    if knots:
        poly = var_width_polygon(P, knots)
        w0, w1 = width_at(knots, 0.0), width_at(knots, arc_length(P)[-1])
    else:
        poly = path_polygon([tuple(p) for p in P], w)
        w0 = w1 = w
    core = region([poly])
    add_region(c, core, "WG")
    if ridge:  # shallow-etched trenches beside the core, flat at the cell ends (the next cell continues them)
        tw = float(params("xsection")["ridge_trench_width"])
        if knots:
            band = var_width_polygon(P, tuple((k, v + 2 * tw) for k, v in knots))
        else:
            band = path_polygon([tuple(p) for p in P], w + 2 * tw)
        add_region(c, region([band]) - core, "SHALLOW_ETCH")
        # unetched silicon beside the trenches up to the gold, flat at the cell ends like the trenches
        m_in, m_out = band_margins()
        if knots:
            b_in = var_width_polygon(P, tuple((k, v + 2 * m_in) for k, v in knots))
            b_out = var_width_polygon(P, tuple((k, v + 2 * m_out) for k, v in knots))
        else:
            b_in = path_polygon([tuple(p) for p in P], w + 2 * m_in)
            b_out = path_polygon([tuple(p) for p in P], w + 2 * m_out)
        add_band(c, region([b_out]) - region([b_in]))
    c.add_port(
        "o1",
        center=(round(float(P[0][0]), 3), round(float(P[0][1]), 3)),
        width=round(w0, 3),
        orientation=round((h0 + 180.0) % 360, 6),
        layer=layer("WG"),
    )
    c.add_port(
        "o2",
        center=(round(float(P[-1][0]), 3), round(float(P[-1][1]), 3)),
        width=round(w1, 3),
        orientation=round(h1 % 360, 6),
        layer=layer("WG"),
    )
    if math.isfinite(rmin):
        c.info["min_bend_radius"] = round(float(rmin), 4)
    _CACHE[name] = c
    _SIG[name] = sig
    return c


def arc_length(P: np.ndarray) -> np.ndarray:
    return np.r_[0.0, np.cumsum(np.hypot(*np.diff(np.asarray(P, float), axis=0).T))]


def width_at(knots: Sequence[tuple[float, float]], s: float | np.ndarray) -> float | np.ndarray:
    ks = np.array([k[0] for k in knots], float)
    kw = np.array([k[1] for k in knots], float)
    return np.interp(s, ks, kw)


def var_width_polygon(P: np.ndarray, knots: Sequence[tuple[float, float]]) -> list[tuple[float, float]]:
    """Outline of centre line P with the width profile `knots`: vertices added at every knot inside the line, sides
    offset along the mitred vertex normals (the centre lines turn at most step_deg per vertex)."""
    P = np.asarray(P, float)
    S = arc_length(P)
    extra = [k[0] for k in knots if 1e-6 < k[0] < S[-1] - 1e-6 and not np.any(np.abs(S - k[0]) < 1e-6)]
    if extra:
        S2 = np.sort(np.r_[S, extra])
        P = np.column_stack([np.interp(S2, S, P[:, 0]), np.interp(S2, S, P[:, 1])])
        S = S2
    W = width_at(knots, S)
    d = np.diff(P, axis=0)
    u = d / np.hypot(*d.T)[:, None]
    nseg = np.column_stack([-u[:, 1], u[:, 0]])
    n = np.vstack([nseg[:1], nseg[:-1] + nseg[1:], nseg[-1:]])
    n /= np.hypot(*n.T)[:, None]
    cosh = np.r_[1.0, (n[1:-1] * nseg[1:]).sum(1), 1.0]
    off = n * (W / 2 / cosh)[:, None]
    L, R = P + off, P - off
    return [tuple(q) for q in np.vstack([L, R[::-1]])]


def wide_profile(P: np.ndarray, base: float, wide: float, min_len: float, taper: float) -> list[tuple[float, float]]:
    """Knots widening every centre-line segment longer than min_len (a straight run) to `wide`, with linear tapers of
    `taper` inside the run at both ends; [] when there is none."""
    S = arc_length(P)
    seg = np.diff(S)
    k: list[tuple[float, float]] = []
    for i in np.nonzero(seg > min_len)[0]:
        a, b = S[i], S[i + 1]
        k += [(a, base), (a + taper, wide), (b - taper, wide), (b, base)]
    if not k:
        return []
    if k[0][0] > 1e-9:
        k.insert(0, (0.0, base))
    if k[-1][0] < S[-1] - 1e-9:
        k.append((float(S[-1]), base))
    return k


def snap(P: np.ndarray, end: Sequence[float]) -> np.ndarray:
    """Move the last point exactly onto `end` (the turtle's float residue is sub-nm); raise when it is off by more."""
    P = np.asarray(P, float).copy()
    d = float(np.hypot(*(P[-1] - np.asarray(end, float))))
    if d > 2e-3:
        raise ValueError(f"centre line ends {d * 1000:.1f} nm from its target {tuple(end)}")
    P[-1] = end
    return P


def clear_cache() -> None:
    _CACHE.clear()
    _SIG.clear()
