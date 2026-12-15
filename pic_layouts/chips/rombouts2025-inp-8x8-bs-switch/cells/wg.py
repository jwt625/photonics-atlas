"""Waveguide centre lines and route cells.

Centre lines are built in um from three primitives and joined tangent-continuously:
  corners(pts, radius, p) polyline with a bend at every interior corner (any turn angle): p 0 = circular arc, p 0.5 =
                          partial Euler. This chip uses circular arcs (cells.yaml xsection.corner_p, measured on the
                          input 3 loop). A corner that does not fit between its neighbours is reduced in 0.5 % steps
                          (fit_corners); the radii used are returned.
  sbend(a, b, axis)       one S-bend between two parallel end directions: two opposite bends without a straight between
                          them that fill the window a-b (cells.yaml xsection.sbend_p: 0 = two circular arcs, so
                          R = (dx^2 + dy^2) / (4 dy); cells/euler.py), for the lateral offsets.
  join([...])             concatenation of pieces whose ends meet.
arclength / cut / at_s    helpers to cut a path at the device faces.

A route cell is one WG polygon (constant width, flat ends) with ports o1 (start) and o2 (end) facing outwards, and
`info.min_bend_radius` = the smallest radius of its corners and S-bends (the bend check reads it). The end faces are
built from the port axes, so an arc that ends at a port cannot tilt the face. Adapted from the InP microwave photonic
filter reconstruction of this project.
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from . import euler
from .common import add_region, layer, params, region

_CACHE: dict[str, gf.Component] = {}
CHUNK = 1500  # centre-line points per drawn piece (3000 polygon vertices)


def fit_corners(
    pts: np.ndarray, radii: list[float], p: float | list[float], step_deg: float, min_radius: float = 0.0
) -> tuple[np.ndarray, list[float]]:
    """euler.smooth with each non-fitting corner reduced by 0.5 % steps until all fit. Returns (points, radii used).
    Raises when a corner would go below min_radius."""
    r = list(radii)
    for _ in range(2000):
        try:
            return euler.smooth(pts, r, step_deg=step_deg, p=p), r
        except euler.CornerFit as e:
            r[e.k] *= 0.995
            if r[e.k] < min_radius:
                raise ValueError(f"corner {e.k} does not fit above {min_radius} um") from None
    raise ValueError("corners do not fit")


def corners(
    pts: Sequence[Sequence[float]],
    radius: float | Sequence[float],
    p: float | Sequence[float] = 0.0,
    min_radius: float = 0.0,
    step_deg: float | None = None,
) -> tuple[np.ndarray, list[float], list[float]]:
    """Smoothed polyline. radius / p: one value, or one per point of pts (end points ignored). Returns (points,
    radii requested, radii used) for the corners that remain after dropping repeated and collinear points."""
    P = np.asarray(pts, float)
    n = len(P)
    xs = params("xsection")
    R = list(radius) if isinstance(radius, list | tuple) else [float(radius)] * n
    Pp = list(p) if isinstance(p, list | tuple) else [float(p)] * n
    keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-9]
    P, R, Pp = P[keep], [v for v, k in zip(R, keep, strict=True) if k], [v for v, k in zip(Pp, keep, strict=True) if k]
    while len(P) >= 3:
        d = np.diff(P, axis=0)
        h = np.arctan2(d[:, 1], d[:, 0])
        turn = (np.diff(h) + np.pi) % (2 * np.pi) - np.pi
        sel = np.r_[True, np.abs(turn) > 1e-9, True]  # collinear interior points carry no bend
        if sel.all():
            break
        P, R, Pp = P[sel], [v for v, k in zip(R, sel, strict=True) if k], [v for v, k in zip(Pp, sel, strict=True) if k]
    if len(P) < 3:
        return P, [], []
    req = [float(v) for v in R[1:-1]]
    sd = float(xs["step_deg"]) if step_deg is None else step_deg
    Q, used = fit_corners(P, req, [float(v) for v in Pp[1:-1]], sd, min_radius)
    return Q, req, used


def sbend(a: Sequence[float], b: Sequence[float], axis: str = "h") -> tuple[np.ndarray, float]:
    """S-bend from a to b, ends parallel to the x axis (axis h) or the y axis (axis v); returns (points, min radius)."""
    ax, ay = float(a[0]), float(a[1])
    bx, by = float(b[0]), float(b[1])
    if axis == "v":
        Q, r = sbend((ay, ax), (by, bx), "h")
        return Q[:, ::-1].copy(), r
    run, rise = abs(bx - ax), by - ay
    if abs(rise) < 1e-6:
        return np.array([[ax, ay], [bx, by]]), math.inf
    pts, rmin, _ = euler.sbend(run, rise, float(params("xsection")["sbend_p"]))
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
        if len(p) == 0:
            continue
        if np.hypot(*(p[0] - out[-1][-1])) > 1e-6:
            raise ValueError(f"pieces do not meet: {out[-1][-1]} vs {p[0]}")
        out.append(p[1:])
    P = np.vstack(out)
    keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-9]
    return P[keep]


def _heading(a: np.ndarray, b: np.ndarray) -> float:
    """Heading a -> b in degrees; snapped to the axis within 0.5 deg (the end segments of an S-bend or arc are
    tangent to the axis; their first chord deviates by half a sampling step)."""
    h = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 360
    k = round(h / 90.0) * 90.0
    return (k % 360) if abs(h - k) < 0.5 else h


def _normal(deg: float) -> np.ndarray:
    """Unit normal (left of the travel direction `deg`), computed from the direction modulo 180 deg so a face shared
    by two cells (one arriving, one leaving) gets the same two corner points."""
    a = math.radians(deg % 180.0)
    n = np.array([-math.sin(a), math.cos(a)])
    return n if (deg % 360.0) < 180.0 else -n


def _strips(P: np.ndarray, w: float, d0: float, d1: float) -> list[list[tuple[float, float]]]:
    """Centre line -> polygon(s): mitred side points computed once; the two end faces normal to the travel directions
    d0 (start) and d1 (end), in degrees, i.e. the port axes. A long line becomes abutting pieces of at most CHUNK
    points that share the exact cross edge at each cut, so the merged WG is one polygon. The GDSII boundary limit is
    8190 points; CHUNK 1500 (3000 vertices per piece) keeps a wide margin."""
    d = np.diff(P, axis=0)
    t = d / np.hypot(d[:, 0], d[:, 1])[:, None]
    nrm = np.stack([-t[:, 1], t[:, 0]], axis=1)
    N = np.empty_like(P)
    N[0], N[-1] = _normal(d0), _normal(d1)
    m = nrm[:-1] + nrm[1:]
    m /= np.hypot(m[:, 0], m[:, 1])[:, None]
    cosh = np.sum(m * nrm[1:], axis=1)
    N[1:-1] = m / cosh[:, None]
    L, R = P + N * w / 2, P - N * w / 2
    cuts = list(range(0, len(P) - 1, CHUNK - 1)) + [len(P) - 1]
    out = []
    for a, b in zip(cuts[:-1], cuts[1:], strict=True):
        out.append([tuple(q) for q in L[a : b + 1]] + [tuple(q) for q in R[a : b + 1][::-1]])
    return out


def route(
    name: str,
    pts: np.ndarray,
    rmin: float = math.inf,
    width: float | None = None,
    h0: float | None = None,
    h1: float | None = None,
) -> gf.Component:
    """Route cell `name` (unique) along centre line pts (um). h0 / h1: port orientations (the mated device port's
    orientation + 180); default from the end chords, snapped to the axis within 0.5 deg. The end faces are normal to
    them."""
    if name in _CACHE:
        return _CACHE[name]
    w = float(width if width is not None else params("xsection")["wg_width"])
    P = np.asarray(pts, float)
    c = gf.Component(name=name)
    a0 = _heading(P[1], P[0]) if h0 is None else h0
    a1 = _heading(P[-2], P[-1]) if h1 is None else h1
    strips = _strips(P, w, a0 + 180.0, a1)
    if len(strips) == 1:
        add_region(c, region(strips), "WG")
    else:
        li = c.kcl.layer(*layer("WG"))
        for poly in strips:
            c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]).to_itype(c.kcl.dbu))
    c.add_port("o1", center=tuple(P[0]), width=w, orientation=round(a0, 6) % 360, layer=layer("WG"))
    c.add_port("o2", center=tuple(P[-1]), width=w, orientation=round(a1, 6) % 360, layer=layer("WG"))
    if math.isfinite(rmin):
        c.info["min_bend_radius"] = round(float(rmin), 4)
    _CACHE[name] = c
    return c


def clear_cache() -> None:
    _CACHE.clear()


def arclength(P: np.ndarray) -> np.ndarray:
    return np.r_[0.0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]


def cut(P: np.ndarray, s0: float, s1: float) -> np.ndarray:
    """Sub-polyline of P between arc lengths s0 < s1 (end points interpolated)."""
    s = arclength(P)

    def at(v: float) -> np.ndarray:
        return np.array([np.interp(v, s, P[:, 0]), np.interp(v, s, P[:, 1])])

    inner = P[(s > s0 + 2e-3) & (s < s1 - 2e-3)]
    return np.vstack([at(s0), inner, at(s1)])
