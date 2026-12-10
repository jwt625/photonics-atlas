"""Double (in-out) Archimedean delay spiral with a centre S-bend: the delay element of one AWG arm.

Geometry (local um, disc centre at the origin):
  arm A   r(theta) = r_e + b (theta - theta_e), b = pitch / pi (two interleaved arms, so adjacent waveguides are one
          pitch apart), from the inner radius r_in to the outer end theta_e = pi/2 + eps, the topmost point of the
          last turn (horizontal tangent, y = r_out exactly)
  arm B   point reflection of arm A (-A), ends at the bottom
  S-bend  two circular arcs through the centre, tangent to arm A at its inner end and point-symmetric (radius about
          r_in / 2)
  leads   1 um straights continue both ends along the (horizontal) end tangents, so the ports are exactly horizontal
Ports: o1 at the top, waveguide leaving west (orientation 180); o2 at the bottom, leaving east (orientation 0).
Tags: outer radius [measured] per disc, pitch [estimate], inner radius solved from the arm length (see build.py).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

LEAD_UM = 1.0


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


def _sbend(r_in: float, r_out: float, pitch: float, n: int | None = None):
    """S-bend data: (P, c, rho, phi0, dphi) of the first arc, from arm A's inner end P to the centre."""
    b, r_e, th_e = _outer_end(r_out, pitch)
    th_s = th_e - (r_e - r_in) / b
    P = np.array([r_in * math.cos(th_s), r_in * math.sin(th_s)])
    dA = np.array([b * math.cos(th_s) - r_in * math.sin(th_s), b * math.sin(th_s) + r_in * math.cos(th_s)])
    t = -dA / np.hypot(*dA)                      # inward travel direction along arm A
    nrm = np.array([-t[1], t[0]])
    if P @ nrm > 0:
        nrm = -nrm
    rho = -(P @ P) / (2 * (P @ nrm))
    c = P + rho * nrm
    phi0 = math.atan2(*(P - c)[::-1])
    phi1 = math.atan2(-c[1], -c[0])
    ccw = (P - c)[0] * t[1] - (P - c)[1] * t[0] > 0
    dphi = (phi1 - phi0) % (2 * math.pi) if ccw else -((phi0 - phi1) % (2 * math.pi))
    return P, c, rho, phi0, dphi, th_s


def length(r_out: float, r_in: float, pitch: float) -> float:
    """Exact centre-line length (um): two Archimedean arms + two S-bend arcs."""
    b, r_e, _ = _outer_end(r_out, pitch)
    _, _, rho, _, dphi, _ = _sbend(r_in, r_out, pitch)
    return 2 * (_arc_len(r_e, b) - _arc_len(r_in, b)) + 2 * rho * abs(dphi) + 2 * LEAD_UM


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


def points(r_out: float, r_in: float, pitch: float, step_deg: float = 2.0) -> np.ndarray:
    """Centre line from o1 (top) to o2 (bottom)."""
    b, r_e, th_e = _outer_end(r_out, pitch)
    P, c, rho, phi0, dphi, th_s = _sbend(r_in, r_out, pitch)
    step = math.radians(step_deg)
    th = np.linspace(th_s, th_e, max(2, int(math.ceil((th_e - th_s) / step)) + 1))
    r = r_e + b * (th - th_e)
    A = np.column_stack([r * np.cos(th), r * np.sin(th)])
    ph = np.linspace(phi0, phi0 + dphi, max(8, int(math.ceil(abs(dphi) / step)) + 1))
    arc1 = c + rho * np.column_stack([np.cos(ph), np.sin(ph)])
    arc1[0], arc1[-1] = P, (0.0, 0.0)
    arc2 = -arc1[::-1]
    lead = A[-1] + np.array([-LEAD_UM, 0.0])
    pts = np.vstack([lead, A[::-1], arc1[1:], arc2[1:], -A[1:], -lead])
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
