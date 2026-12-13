"""Partial Euler bends (Vogelbacher et al., Opt. Express 27, 31394 (2019)): the curve of gdsfactory's `euler` with
p = 0.5 and use_eff = False (`radius` = minimum radius of curvature), sampled by arc length, plus an Euler S-bend and
corner smoothing of a polyline.

Curvature rises linearly from 0 to 1 / radius over p * angle / 2 of turning, stays at 1 / radius for (1 - p) * angle
and falls back to 0, so every bend starts and ends with zero curvature: a straight, a bend and an S-bend join without
a tangent or curvature break. Segments are equal in arc length and turn at most `step_deg` each.
"""

from __future__ import annotations

import functools
import math

import numpy as np

P_EULER = 0.5  # [assumed] gdsfactory default partial-Euler fraction
STEP_DEG = 0.5  # [assumed] largest turn per centre-line vertex


class CornerFit(ValueError):
    def __init__(self, k: int) -> None:
        super().__init__(f"corner {k} does not fit")
        self.k = k


def heading(s: np.ndarray, radius: float, alpha: float, p: float) -> np.ndarray:
    """Heading (rad) along a left-turning bend at arc length s (alpha > 0)."""
    se = p * alpha * radius
    S = radius * alpha * (1 + p)
    out = np.where(s <= se, s * s / (2 * se * radius) if se > 0 else 0.0, 0.0)
    mid = (s > se) & (s < S - se)
    out = np.where(mid, p * alpha / 2 + (s - se) / radius, out)
    end = s >= S - se
    return np.where(end, alpha - ((S - s) ** 2 / (2 * se * radius) if se > 0 else 0.0), out)


def points(
    radius: float, angle: float, p: float = P_EULER, step_deg: float = STEP_DEG, max_seg_um: float | None = None
) -> np.ndarray:
    """Centre line from (0, 0) heading +x; left turn for angle > 0 (degrees)."""
    alpha = math.radians(abs(angle))
    if alpha == 0:
        return np.array([[0.0, 0.0]])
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


def enclosure(radius: float, angle: float, p: float = P_EULER) -> float:
    """Distance from a corner to each tangent point of the symmetric Euler bend that rounds it."""
    b = points(radius, angle, p, 2.0)
    chord = float(np.hypot(*b[-1]))
    return chord / (2 * math.cos(math.radians(angle) / 2))


def _unit_end(theta: float, p: float = P_EULER, n: int = 4000) -> tuple[float, float]:
    S = theta * (1 + p)
    sm = (np.arange(n) + 0.5) * (S / n)
    h = heading(sm, 1.0, theta, p)
    return float(np.cos(h).sum() * S / n), float(np.sin(h).sum() * S / n)


@functools.lru_cache(maxsize=4096)
def _sbend_solve(run: float, rise: float, p: float) -> tuple[float, float]:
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
    run: float, rise: float, p: float = P_EULER, step_deg: float = STEP_DEG, max_seg_um: float = 2.0
) -> tuple[np.ndarray, float]:
    """One S-bend from (0, 0) to (run, rise), parallel to x at both ends: an Euler bend and its point reflection, no
    straight in between (curvature zero at both ends and at the inflection). Returns (points, minimum radius um)."""
    if abs(rise) < 1e-9:
        return np.array([[0.0, 0.0], [run, 0.0]]), math.inf
    th, R = _sbend_solve(round(run, 9), round(abs(rise), 9), p)
    half = points(R, math.degrees(th), p, step_deg, max_seg_um)
    E = half[-1]
    pts = np.vstack([half, (2 * E - half[::-1])[1:]])
    pts[:, 0] *= run / pts[-1, 0]
    pts[:, 1] *= abs(rise) / pts[-1, 1]
    if rise < 0:
        pts[:, 1] *= -1
    return pts, R


def smooth(pts: np.ndarray, radii: list[float], step_deg: float = STEP_DEG) -> np.ndarray:
    """Polyline with a symmetric Euler bend of radii[k] at interior corner k + 1. Raises CornerFit(k) when corner k's
    bend and its neighbours' do not fit on the segments between them."""
    pts = np.asarray(pts, float)
    d = np.diff(pts, axis=0)
    L = np.hypot(*d.T)
    u = d / L[:, None]
    h = np.arctan2(u[:, 1], u[:, 0])
    turn = np.degrees((np.diff(h) + np.pi) % (2 * np.pi) - np.pi)
    bends, enc = [], []
    for k, t in enumerate(turn):
        b = points(radii[k], t, P_EULER, step_deg)
        chord = float(np.hypot(*b[-1]))
        bends.append(b)
        enc.append(chord / (2 * math.cos(math.radians(t) / 2)) if abs(t) > 1e-9 else 0.0)
    for j in range(len(L)):
        need = (enc[j - 1] if j >= 1 else 0.0) + (enc[j] if j < len(enc) else 0.0)
        if need > L[j] + 1e-9:
            ks = [k for k in (j - 1, j) if 0 <= k < len(enc)]
            raise CornerFit(max(ks, key=lambda k: radii[k]))
    out = [pts[:1]]
    for k, b in enumerate(bends):
        c, s_ = math.cos(h[k]), math.sin(h[k])
        start = pts[k + 1] - u[k] * enc[k]
        out.append(start + b @ np.array([[c, s_], [-s_, c]]))
    out.append(pts[-1:])
    P = np.vstack(out)
    keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-9]
    return P[keep]


def fit_radii(pts: np.ndarray, r_max: float | list[float], r_min: float, shrink: float = 0.97
              ) -> tuple[np.ndarray, list[float]]:
    """Smooth a polyline with the largest radius per corner up to r_max (one value, or one per interior corner) that
    fits (shrinking the conflicting corner); raises ValueError when a corner would need less than r_min."""
    pts = np.asarray(pts, float)
    n = max(0, len(pts) - 2)
    radii = [float(v) for v in r_max] if isinstance(r_max, (list, tuple)) else [float(r_max)] * n
    if len(radii) != n:
        raise ValueError(f"{len(radii)} radii for {n} corners")
    for _ in range(4000):
        try:
            return smooth(pts, radii), radii
        except CornerFit as e:
            radii[e.k] *= shrink
            if radii[e.k] < r_min:
                raise ValueError(
                    f"corner {e.k + 1} at {pts[e.k + 1].round(1).tolist()} needs a bend under {r_min} um"
                ) from None
    raise ValueError("radius fit did not converge")
