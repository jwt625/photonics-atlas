"""Waveguide routes, extruded to the 2 um guide width.

Two kinds:
  wgm_route    straight runs joined by whispering-gallery corners (cells/common.py wgm_bend, 20 um, deep etched)
               [paper: p.1 Sec. II, the deep etch is used for the 20 um whispering-gallery bends]; the corners of the
               output, calibration and drop routes are sharp on the mask drawing (under 2 px), so they are these bends.
               Each corner carries its deep-etch window (sector r 14-29 um and up to 44.1 um along each arm, minus the
               core). Cell info `min_bend_radius` = 20 (the guide centre line at the bend ends).
  euler_route  a polyline with a partial Euler bend at every corner (cells/euler.py, p = 0.5), or one Euler S-bend: the
               tap loops and the photodiode S-bends, which are round on the drawing. Cell info `min_bend_radius` = the
               smallest radius drawn.
Ports: o1 at the start (facing back along the route), o2 at the end (facing forward).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, deep_window, layer, params, path_polygon, region, snap, wgm_bend


def wg_width() -> float:
    return float(params("waveguide")["width_um"])


def length(C: np.ndarray) -> float:
    return float(np.hypot(*np.diff(np.asarray(C, float), axis=0).T).sum())


def _ports(c: gf.Component, a: np.ndarray, ha: float, b: np.ndarray, hb: float, w: float) -> None:
    c.add_port("o1", center=tuple(snap(a)), width=w, orientation=round((ha + 180) % 360, 6), layer=layer("WG"))
    c.add_port("o2", center=tuple(snap(b)), width=w, orientation=round(hb % 360, 6), layer=layer("WG"))


def _heading(d: np.ndarray) -> float:
    return math.degrees(math.atan2(d[1], d[0]))


def wgm_corners(pts) -> list[dict]:
    """Per interior corner: centre, start angle, sweep, tangent points (um)."""
    pts = np.asarray(pts, float)
    R = float(params("wgm")["radius_um"])
    out = []
    for k in range(1, len(pts) - 1):
        u = pts[k] - pts[k - 1]
        v = pts[k + 1] - pts[k]
        u, v = u / np.hypot(*u), v / np.hypot(*v)
        cr = u[0] * v[1] - u[1] * v[0]
        th = math.acos(max(-1.0, min(1.0, float(u @ v))))
        T = R * math.tan(th / 2)
        A, B = pts[k] - T * u, pts[k] + T * v
        n = np.array([-u[1], u[0]]) * (1 if cr > 0 else -1)  # toward the centre
        Q = A + R * n
        a0 = _heading(A - Q)
        out.append({"Q": Q, "a0": a0, "sweep": math.degrees(th) * (1 if cr > 0 else -1), "A": A, "B": B, "T": T})
    return out


def wgm_route(name: str, pts) -> gf.Component:
    """Route through the corner points `pts` (um, absolute) with a whispering-gallery bend at every corner."""
    pts = np.asarray(pts, float)
    w = wg_width()
    taper = float(params("ring")["taper_um"])
    half = float(params("wgm")["deep_half_um"])
    cs = wgm_corners(pts)
    for k in range(len(pts) - 1):
        L = float(np.hypot(*(pts[k + 1] - pts[k])))
        need = (cs[k - 1]["T"] if k >= 1 else 0.0) + (cs[k]["T"] if k < len(cs) else 0.0)
        if need > L + 1e-6:
            raise ValueError(f"{name}: segment {k} of {L:.1f} um holds no {need:.1f} um of bends")
    core, win = [], []
    prev = pts[0]
    for c_ in cs:
        core.append(path_polygon([prev, c_["A"]], w))
        core.append(wgm_bend(c_["Q"], c_["a0"], c_["sweep"]))
        win.append(deep_window(c_["Q"], c_["a0"], c_["sweep"]))
        prev = c_["B"]
    core.append(path_polygon([prev, pts[-1]], w))
    # deep windows along the arms: the taper length, at most half of a run shared with another corner, never past a
    # route end
    n_c = len(cs)
    for k, c_ in enumerate(cs):
        back = (cs[k - 1]["B"], True) if k >= 1 else (pts[0], False)
        ahead = (cs[k + 1]["A"], True) if k + 1 < n_c else (pts[-1], False)
        for P0, (P1, shared) in ((c_["A"], back), (c_["B"], ahead)):
            d = P1 - P0
            L = float(np.hypot(*d))
            if L < 1e-6:
                continue
            ln = min(taper, L / 2 if shared else L)
            u = d / L
            nv = np.array([-u[1], u[0]]) * half
            E = P0 + u * ln
            win.append([tuple(P0 + nv), tuple(E + nv), tuple(E - nv), tuple(P0 - nv)])
    c = gf.Component(name=name)
    rc = region(core)
    add_region(c, rc, "WG")
    if win:
        add_region(c, region(win) - rc, "DEEP")
    _ports(c, pts[0], _heading(pts[1] - pts[0]), pts[-1], _heading(pts[-1] - pts[-2]), w)
    if cs:
        c.info["min_bend_radius"] = float(params("wgm")["radius_um"])
    c.info["length_um"] = round(length(pts), 3)
    return c


def straight(name: str, a, b) -> gf.Component:
    return wgm_route(name, [a, b])


def euler_centre(pts, r_max: float | list[float]) -> tuple[np.ndarray, list[float]]:
    pts = np.asarray(pts, float)
    if len(pts) <= 2:
        return pts, []
    return euler.fit_radii(pts, r_max, float(params("waveguide")["min_radius_um"]))


def sbend_points(p, q, heading_deg: float) -> tuple[np.ndarray, float]:
    """One Euler S-bend from p to q, both ends along heading_deg."""
    a = math.radians(heading_deg)
    u = np.array([math.cos(a), math.sin(a)])
    n = np.array([-u[1], u[0]])
    d = np.asarray(q, float) - np.asarray(p, float)
    run, rise = float(d @ u), float(d @ n)
    if run <= 0:
        raise ValueError(f"S-bend end {q} is not ahead of {p}")
    loc, R = euler.sbend(run, rise)
    out = np.asarray(p, float) + loc[:, :1] * u + loc[:, 1:] * n
    out[0], out[-1] = p, q
    return out, R


def euler_route(name: str, C: np.ndarray, min_radius: float) -> gf.Component:
    """Route cell from a smoothed centre line C (um, absolute)."""
    w = wg_width()
    C = np.asarray(C, float)
    c = gf.Component(name=name)
    add_region(c, region([path_polygon(C, w)]), "WG")
    _ports(c, C[0], _heading(C[1] - C[0]), C[-1], _heading(C[-1] - C[-2]), w)
    if math.isfinite(min_radius):
        c.info["min_bend_radius"] = round(float(min_radius), 3)
    c.info["length_um"] = round(length(C), 3)
    return c
