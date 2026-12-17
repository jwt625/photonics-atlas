"""Partial Euler bend (Vogelbacher et al., Opt. Express 27, 31394 (2019)), the curve of gdsfactory's `euler` with
p = 0.5 and use_eff = False (`radius` = minimum radius of curvature), sampled by arc length.

Sampled here instead of gf.path.euler so that the number of points follows the turning angle (at most `step_deg` per
segment, equal arc length; at 20 um and 1 deg: 0.35 um chords, chord sagitta 0.76 nm).

p = 0 gives circular arcs. Every bend of this chip is drawn as one: the couplers, the filters and the loop corners were
measured as 20 um arcs on the picture (config/cells.yaml, section bends).
"""

from __future__ import annotations

import math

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


def smooth(pts: np.ndarray, radii: list[float], step_deg: float = STEP_DEG, p: float = P_EULER) -> np.ndarray:
    """Polyline with an Euler bend of its own minimum radius at each interior corner (radii[k] for corner k + 1),
    placed like gf.path.smooth (symmetric bend between the two tangent points). p = 0 gives circular arcs.
    Raises CornerFit(k) when corner k's bend and its neighbours' do not fit on the segments between them."""
    pts = np.asarray(pts, float)
    d = np.diff(pts, axis=0)
    L = np.hypot(*d.T)
    u = d / L[:, None]
    h = np.arctan2(u[:, 1], u[:, 0])
    turn = np.degrees((np.diff(h) + np.pi) % (2 * np.pi) - np.pi)
    bends, enc = [], []
    for k, t in enumerate(turn):
        b = points(radii[k], t, p, step_deg)
        chord = float(np.hypot(*b[-1]))
        bends.append(b)
        enc.append(chord / (2 * math.cos(math.radians(t) / 2)))
    for j in range(len(L)):  # segment j joins corner j - 1 and corner j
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


class CornerFit(ValueError):
    def __init__(self, k: int) -> None:
        super().__init__(f"corner {k} does not fit")
        self.k = k
