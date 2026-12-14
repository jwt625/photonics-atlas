"""Partial Euler bend (Vogelbacher et al., Opt. Express 27, 31394 (2019)), the curve of gdsfactory's `euler` with
p = 0.5 and use_eff = False (`radius` = minimum radius of curvature), sampled by arc length.

Why not gf.path.euler directly (gdsfactory 9.23): its default sampling forces at least 360 / angle + 1 points, so the
sub-degree corners get thousands of points a few nm apart (on the 1 nm grid they collapse into a staircase), and its
`angular_step` mode returns a single point for angles under about 1 deg. Same curve here:
curvature rises linearly from 0 to 1 / radius over p * angle / 2 of turning, stays at 1 / radius for (1 - p) * angle,
and falls back to 0; total length radius * angle * (1 + p). Segments are equal in arc length and turn at most
`step_deg` each (at the minimum radius 150 um and 0.5 deg: 1.3 um chords, chord sagitta 1.4 nm, about the 1 nm grid).

Use as the bend of gf.path.smooth: gf.path.smooth(points, radius=R, bend=euler.bend). smooth() places each bend
from its chord (symmetric curve), so any symmetric bend function works there.

Copied from the InP switch reconstruction of this project; smooth() takes p per corner (p = 0: circular arcs, used for
the racetrack turns and the routing corners whose circle fits on the picture fix them).
"""

from __future__ import annotations

import functools
import math

import gdsfactory as gf
import numpy as np

P_EULER = 0.5  # [assumed] gdsfactory default partial-Euler fraction
STEP_DEG = 1.0  # [assumed] largest turn per centre-line vertex


def heading(s: np.ndarray, radius: float, alpha: float, p: float) -> np.ndarray:
    """Heading (rad) along the bend at arc length s (CCW, alpha > 0)."""
    se = p * alpha * radius  # length of each Euler (clothoid) section
    S = radius * alpha * (1 + p)  # total length
    out = np.where(s <= se, s * s / (2 * se * radius) if se > 0 else 0.0, 0.0)
    mid = (s > se) & (s < S - se)
    out = np.where(mid, p * alpha / 2 + (s - se) / radius, out)
    end = s >= S - se
    out = np.where(end, alpha - ((S - s) ** 2 / (2 * se * radius) if se > 0 else 0.0), out)
    return out


def points(
    radius: float, angle: float, p: float = P_EULER, step_deg: float = STEP_DEG, max_seg_um: float | None = None
) -> np.ndarray:
    """Centre line from (0, 0) heading +x; turns left for angle > 0. Equal arc-length segments, each turning at most
    step_deg (and at most max_seg_um long); positions integrated on a 64x finer grid (midpoint rule, error well under
    1e-6 um)."""
    alpha = math.radians(abs(angle))
    if alpha == 0:
        return np.array([[0.0, 0.0], [0.0, 0.0]])
    S = radius * alpha * (1 + p)
    n = max(2, math.ceil(alpha * (1 + p) / math.radians(step_deg)))
    if max_seg_um:
        n = max(n, math.ceil(S / max_seg_um))
    m = 64
    sf = np.linspace(0.0, S, n * m + 1)
    smid = 0.5 * (sf[:-1] + sf[1:])
    h = heading(smid, radius, alpha, p)
    ds = S / (n * m)
    xy = np.vstack([[0.0, 0.0], np.cumsum(np.column_stack([np.cos(h), np.sin(h)]) * ds, axis=0)])[::m]
    if angle < 0:
        xy[:, 1] *= -1
    return xy


def bend(radius: float = 6.0, angle: float = 90.0, p: float = P_EULER, step_deg: float = STEP_DEG) -> gf.Path:
    """gf.Path of a partial Euler bend; `radius` is the minimum radius of curvature (gdsfactory use_eff=False)."""
    pth = gf.Path(points(radius, angle, p, step_deg))
    pth.info["Rmin"] = radius
    pth.start_angle, pth.end_angle = 0.0, angle
    return pth


def _unit_end(theta: float, p: float = P_EULER, n: int = 4000) -> tuple[float, float]:
    """End point of a unit-minimum-radius Euler bend turning theta (rad), midpoint rule on n samples."""
    S = theta * (1 + p)
    sm = (np.arange(n) + 0.5) * (S / n)
    h = heading(sm, 1.0, theta, p)
    return float(np.cos(h).sum() * S / n), float(np.sin(h).sum() * S / n)


@functools.lru_cache(maxsize=4096)
def _sbend_solve(run: float, rise: float, p: float) -> tuple[float, float]:
    """(theta rad, minimum radius um) of the S-bend made of two opposite Euler bends that spans run x |rise|: the
    ratio rise / run fixes theta, the run then fixes the radius (the curve scales with it)."""
    target = abs(rise) / run
    lo, hi = 1e-9, math.radians(89.9)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        ex, ey = _unit_end(mid, p)
        if ey / ex < target:
            lo = mid
        else:
            hi = mid
    th = 0.5 * (lo + hi)
    ex, _ = _unit_end(th, p)
    return th, run / (2 * ex)


def sbend(
    run: float, rise: float, p: float = P_EULER, step_deg: float = STEP_DEG, max_seg_um: float = 0.5
) -> tuple[np.ndarray, float, float]:
    """One S-bend from (0, 0) to (run, rise), horizontal at both ends: an Euler bend turning theta followed by its
    point reflection (turning back by theta). Curvature is zero at both ends and at the inflection in the middle, so it
    is continuous everywhere; no straight section. Returns (points, minimum radius um, length um)."""
    th, R = _sbend_solve(round(run, 9), round(abs(rise), 9), p)
    half = points(R, math.degrees(th), p, step_deg, max_seg_um)
    E = half[-1]
    pts = np.vstack([half, (2 * E - half[::-1])[1:]])
    pts[:, 0] *= run / pts[-1, 0]  # bisection residual (relative 1e-15) onto the exact end
    pts[:, 1] *= abs(rise) / pts[-1, 1]
    if rise < 0:
        pts[:, 1] *= -1
    return pts, R, 2 * R * th * (1 + p)


def smooth(pts: np.ndarray, radii: list[float], step_deg: float = STEP_DEG,
           p: float | list[float] = P_EULER) -> np.ndarray:
    """Polyline with an Euler bend of its own minimum radius at each interior corner (radii[k] for corner k + 1),
    placed like gf.path.smooth (symmetric bend between the two tangent points). p = 0 gives circular arcs; p may be
    one value or one per corner. Raises CornerFit(k) when corner k's bend and its neighbours' do not fit on the
    segments between them."""
    pts = np.asarray(pts, float)
    ps = list(p) if isinstance(p, list | tuple) else [float(p)] * max(0, len(pts) - 2)
    d = np.diff(pts, axis=0)
    L = np.hypot(*d.T)
    u = d / L[:, None]
    h = np.arctan2(u[:, 1], u[:, 0])
    turn = np.degrees((np.diff(h) + np.pi) % (2 * np.pi) - np.pi)
    bends, enc = [], []
    for k, t in enumerate(turn):
        b = points(radii[k], t, ps[k], step_deg)
        chord = float(np.hypot(*b[-1]))
        bends.append(b)
        enc.append(chord / (2 * math.cos(math.radians(t) / 2)))
    for j in range(len(L)):  # segment j joins corner j - 1 and corner j
        need = (enc[j - 1] if j >= 1 else 0.0) + (enc[j] if j < len(enc) else 0.0)
        if need > L[j] + 1e-9:
            ks = [k for k in (j - 1, j) if 0 <= k < len(enc)]
            soft = [k for k in ks if ps[k] > 0] or ks  # reduce an Euler corner before a circular (measured) one
            raise CornerFit(max(soft, key=lambda k: radii[k]))
    out = [pts[:1]]
    for k, b in enumerate(bends):
        c, s_ = math.cos(h[k]), math.sin(h[k])
        start = pts[k + 1] - u[k] * enc[k]
        out.append(start + b @ np.array([[c, s_], [-s_, c]]))
    out.append(pts[-1:])
    P = np.vstack(out)
    keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-9]
    return P[keep]


class CornerFit(ValueError):
    def __init__(self, k: int) -> None:
        super().__init__(f"corner {k} does not fit")
        self.k = k
