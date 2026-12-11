"""Double (in-out) Archimedean delay spiral with a curvature-continuous centre S-bend: the delay element of one AWG arm.

Geometry (local um, disc centre at the origin):
  arm A   r(theta) = r_e + b (theta - theta_e), b = pitch / pi (two interleaved arms, so adjacent waveguides are one
          pitch apart), from the inner radius r_in to the outer end theta_e = pi/2 + eps, the topmost point of the
          last turn (horizontal tangent, y = r_out exactly)
  arm B   point reflection of arm A (-A), ends at the bottom
  S-bend  from arm A's inner end P to the centre and on (point-symmetric) to arm B's inner end. Each half has the
          curvature kappa(s) = (1 - s / L) (kappa_A + c s / L): it starts with the curvature of the Archimedean arm at
          P (kappa_A, so curvature is continuous there) and ends at zero curvature at the centre (the inflection of
          the point-symmetric S, so curvature is continuous there too). L and c are solved so the half ends exactly
          at the centre; the tangent is continuous everywhere by construction. Minimum radius about r_in / 3.
  leads   1 um straights continue both ends along the (horizontal) end tangents, so the ports are exactly horizontal
Ports: o1 at the top, waveguide leaving west (orientation 180); o2 at the bottom, leaving east (orientation 0).
Tags: outer radius [measured] per disc, pitch [estimate], inner radius solved from the arm length (see build.py).
"""

from __future__ import annotations

import functools
import math

import gdsfactory as gf
import numpy as np

LEAD_UM = 1.0
_GX, _GW = np.polynomial.legendre.leggauss(160)
_GU = 0.5 * (_GX + 1.0)        # Gauss-Legendre nodes on [0, 1]
_GW = 0.5 * _GW


def _outer_end(r_out: float, pitch: float) -> tuple[float, float, float]:
    """(b, r_e, theta_e): spiral constant, radius and angle of the topmost point at height r_out."""
    b = pitch / math.pi
    r_e = r_out
    eps = 0.0
    for _ in range(20):
        eps = math.atan(b / r_e)
        r_e = r_out / math.cos(eps)
    return b, r_e, math.pi / 2 + eps


def port_xy(r_out: float, pitch: float) -> tuple[tuple[float, float], tuple[float, float]]:
    """Local (o1, o2) port positions; independent of the inner radius."""
    _, r_e, th = _outer_end(r_out, pitch)
    p = (r_e * math.cos(th) - LEAD_UM, r_e * math.sin(th))
    return p, (-p[0], -p[1])


def _arc_len(r: float, b: float) -> float:
    return (r * math.sqrt(r * r + b * b) + b * b * math.asinh(r / b)) / (2 * b)


def _start(r_in: float, b: float) -> tuple[float, float]:
    """Canonical frame (P on the +x axis at radius r_in): heading psi0 (rad) of arm A traversed inward at P and its
    signed curvature there (clockwise, negative)."""
    psi0 = math.atan2(-r_in, -b)
    kap = -(r_in * r_in + 2 * b * b) / (r_in * r_in + b * b) ** 1.5
    return psi0, kap


def _psi(u: np.ndarray, L: float, c: float, psi0: float, k0: float) -> np.ndarray:
    return psi0 + L * (k0 * (u - u * u / 2) + c * (u * u / 2 - u ** 3 / 3))


def _end(L: float, c: float, psi0: float, k0: float) -> np.ndarray:
    """End point of one half, relative to P (Gauss-Legendre, 160 nodes)."""
    ps = _psi(_GU, L, c, psi0, k0)
    return L * np.array([_GW @ np.cos(ps), _GW @ np.sin(ps)])


def _solve_half(r_in: float, b: float, guess: tuple[float, float] | None = None) -> tuple[float, float]:
    """(L, c) of one S-bend half from P = (r_in, 0) to the origin (Newton, numeric Jacobian)."""
    psi0, k0 = _start(r_in, b)
    target = np.array([-r_in, 0.0])
    if guess is None:                       # circular arc through P and the origin, tangent at P
        t = np.array([math.cos(psi0), math.sin(psi0)])
        P = np.array([r_in, 0.0])
        nrm = np.array([-t[1], t[0]])
        if P @ nrm > 0:
            nrm = -nrm
        rho = -(P @ P) / (2 * (P @ nrm))
        cc = P + rho * nrm
        phi0 = math.atan2(*(P - cc)[::-1])
        phi1 = math.atan2(-cc[1], -cc[0])
        dphi = -((phi0 - phi1) % (2 * math.pi))     # clockwise, as arm A turns inward
        L = rho * abs(dphi)
        guess = (L, 6 * (dphi / L - k0 / 2))
    L, c = guess
    for _ in range(60):
        f = _end(L, c, psi0, k0) - target
        if np.hypot(*f) < 1e-10:
            break
        hL, hc = 1e-6 * L, 1e-6 * max(abs(c), 1e-6)
        J = np.column_stack([(_end(L + hL, c, psi0, k0) - target - f) / hL,
                             (_end(L, c + hc, psi0, k0) - target - f) / hc])
        dL, dc = np.linalg.solve(J, -f)
        lam = 1.0
        while L + lam * dL <= 0:
            lam /= 2
        L, c = L + lam * dL, c + lam * dc
    else:
        raise ValueError(f"spiral S-bend did not converge at r_in {r_in}")
    return L, c


TABLE_R = (4.0, 1000.0, 1597)   # r_in grid of the S-bend table (um): 0.625 um steps


@functools.lru_cache(maxsize=8)
def _table(b: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """S-bend half (L, c) on an r_in grid (continuation from the circular-arc guess), for fast length() in the
    inner-radius solve; points() solves exactly at its own r_in."""
    rs = np.linspace(*TABLE_R[:2], TABLE_R[2])
    Ls, cs = np.empty(len(rs)), np.empty(len(rs))
    g = None
    for i, r in enumerate(rs):
        Ls[i], cs[i] = g = _solve_half(float(r), b, g)
    return rs, Ls, cs


def _half(r_in: float, b: float) -> tuple[float, float]:
    """Exact (L, c) at r_in, warm-started from the table."""
    rs, Ls, cs = _table(round(b, 12))
    if not rs[0] <= r_in <= rs[-1]:
        return _solve_half(r_in, b)
    return _solve_half(r_in, b, (float(np.interp(r_in, rs, Ls)), float(np.interp(r_in, rs, cs))))


def _half_len_fast(r_in: float, b: float) -> float:
    rs, Ls, _ = _table(round(b, 12))
    if not rs[0] <= r_in <= rs[-1]:
        return _solve_half(r_in, b)[0]
    return float(np.interp(r_in, rs, Ls))


def sbend_min_radius(r_in: float, pitch: float) -> float:
    """Minimum radius of curvature of the centre S-bend (um)."""
    b = pitch / math.pi
    L, c = _half(r_in, b)
    _, k0 = _start(r_in, b)
    u = np.linspace(0, 1, 2001)
    return float(1 / np.abs((1 - u) * (k0 + c * u)).max())


def length(r_out: float, r_in: float, pitch: float) -> float:
    """Centre-line length (um): two Archimedean arms + two S-bend halves + two leads. The S-bend half length is
    interpolated from a solved table (relative error under 1e-6); build.py corrects the residual on the drawn
    polyline."""
    b, r_e, _ = _outer_end(r_out, pitch)
    return 2 * (_arc_len(r_e, b) - _arc_len(r_in, b)) + 2 * _half_len_fast(r_in, b) + 2 * LEAD_UM


def solve_inner_radius(r_out: float, pitch: float, target_um: float, r_in_min: float) -> tuple[float, str]:
    """Inner radius giving the target length; (r_in, status) with status ok | too_long | too_short."""
    lo, hi = r_in_min, r_out - 2 * pitch
    if hi <= lo:
        return lo, "too_short"
    if target_um > length(r_out, lo, pitch):
        return lo, "too_long"
    if target_um < length(r_out, hi, pitch):
        return hi, "too_short"
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if length(r_out, mid, pitch) > target_um:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi), "ok"


def _sbend_half_points(r_in: float, b: float, th_s: float, step: float) -> np.ndarray:
    """First S-bend half from P (angle th_s, radius r_in) to the origin; equal arc-length segments, each turning at
    most `step` rad; positions integrated on a 32x finer grid (midpoint rule), end set exactly to the origin."""
    L, c = _half(r_in, b)
    psi0, k0 = _start(r_in, b)
    u = np.linspace(0, 1, 4001)
    kmax = float(np.abs((1 - u) * (k0 + c * u)).max())
    n = max(8, math.ceil(kmax * L / step))
    m = 32
    uf = np.linspace(0, 1, n * m + 1)
    ps = _psi(0.5 * (uf[:-1] + uf[1:]), L, c, psi0, k0)
    xy = np.vstack([[0.0, 0.0], np.cumsum(np.column_stack([np.cos(ps), np.sin(ps)]) * (L / (n * m)), axis=0)])[::m]
    xy += (r_in, 0.0)
    xy[-1] = (0.0, 0.0)
    co, si = math.cos(th_s), math.sin(th_s)
    return xy @ np.array([[co, si], [-si, co]])


def points(r_out: float, r_in: float, pitch: float, step_deg: float = 2.0) -> np.ndarray:
    """Centre line from o1 (top) to o2 (bottom)."""
    b, r_e, th_e = _outer_end(r_out, pitch)
    th_s = th_e - (r_e - r_in) / b
    step = math.radians(step_deg)
    th = np.linspace(th_s, th_e, max(2, int(math.ceil((th_e - th_s) / step)) + 1))
    r = r_e + b * (th - th_e)
    A = np.column_stack([r * np.cos(th), r * np.sin(th)])
    half1 = _sbend_half_points(r_in, b, th_s, step)
    half1[0] = A[0]
    half2 = -half1[::-1]
    lead = A[-1] + np.array([-LEAD_UM, 0.0])
    pts = np.vstack([lead, A[::-1], half1[1:], half2[1:], -A[1:], -lead])
    keep = np.r_[True, np.hypot(*np.diff(pts, axis=0).T) > 1e-6]
    return pts[keep]


def _outline_chunks(pts: np.ndarray, width: float, max_pts: int = 2000) -> list[np.ndarray]:
    """Waveguide outline polygons for a centre line, split into chunks of at most 2 * max_pts vertices (GDSII limit
    8190) that overlap by one segment. Vertex normals are computed once for the whole line, so neighbouring chunks
    share their edge vertices exactly (no seam gap)."""
    d = np.diff(pts, axis=0)
    d /= np.hypot(*d.T)[:, None]
    nseg = np.column_stack([-d[:, 1], d[:, 0]])
    nv = np.vstack([nseg[:1], nseg[:-1] + nseg[1:], nseg[-1:]])
    nv /= np.hypot(*nv.T)[:, None]
    left, right = pts + nv * width / 2, pts - nv * width / 2
    out = []
    i0 = 0
    while i0 < len(pts) - 1:
        i1 = min(i0 + max_pts, len(pts) - 1)
        out.append(np.vstack([left[i0:i1 + 1], right[i0:i1 + 1][::-1]]))
        i0 = i1 - 1 if i1 < len(pts) - 1 else i1
    return out


def spiral_double(name: str, r_out: float, r_in: float, pitch: float, width: float, layer: tuple[int, int],
                  step_deg: float = 2.0) -> gf.Component:
    """Delay spiral cell (instance this with the arm's netlist id). Outline in overlapping chunks (GDSII vertex
    limit); ports exactly horizontal (straight leads)."""
    pts = points(r_out, r_in, pitch, step_deg)
    c = gf.Component(name=name)
    for poly in _outline_chunks(pts, width):
        c.add_polygon(np.round(poly, 4), layer=layer)
    c.add_port("o1", center=tuple(np.round(pts[0], 4)), width=width, orientation=180, layer=layer,
               port_type="optical")
    c.add_port("o2", center=tuple(np.round(pts[-1], 4)), width=width, orientation=0, layer=layer,
               port_type="optical")
    c.info["r_out_um"] = round(r_out, 3)
    c.info["r_in_um"] = round(r_in, 3)
    c.info["pitch_um"] = round(pitch, 4)
    c.info["length_um"] = round(float(np.hypot(*np.diff(pts, axis=0).T).sum()), 3)
    return c
