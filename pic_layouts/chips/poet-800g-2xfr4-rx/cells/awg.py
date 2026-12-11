"""Arrayed waveguide grating (AWG) demultiplexer: two slab star couplers joined by an arch of arms, with dummy ports
on the output face.

Two demultiplexers are stated (Lightwave 2023, POET press coverage); the picture shows each as two dark star blobs
joined by an iridescent arch (owner reading, confirmed on the picture). Measured: star blob centres, sizes and
arm-band directions, the arch inner and outer edge at its top, the arm-band width near the input star
(config/placement.yaml). Arm count, pitches, slab length and tapers are not resolved (config/cells.yaml `awg`, each
[assumed] or [estimate]).

Star coupler (local frame: array-face centre at the origin, array side toward +x, focal point F = (-L, 0)):
  array face  arc of radius L about F; array port m at angle a_m = (m - (n - 1) / 2) d_a / L, radial taper outward
  I/O face    ports on the Rowland circle (radius L / 2, through F) at arc pitch d_io, each aimed at the array-face
              centre; taper, then a straight stub (routes start at the stub end)
  placement   the slab midpoint (-L / 2, 0) at the measured blob centre, +x along the measured arm-band direction
Arms: array port i of the input star (counted counter-clockwise) pairs with port n - 1 - i of the output star, so the
arches nest without crossing. Each arm: its radial port ray, a fan-in corner onto a leg parallel to the star axis at
offset (i - (n - 1) / 2) x leg_pitch_um (fan_radius_um, or the largest that fits), the apex corner where the two legs
meet, the mirror fan-out corner, the output port; partial Euler bends at all three corners. The innermost arm takes
the largest apex radius that fits; the two star axes are tilted by a common angle d (input + d, output - d, |d| within
the reading tolerance `axis_fit_max_deg`) so that it peaks at the measured inner edge of the arch. The outermost
arm's apex radius puts its top at the measured outer edge; apex radii in between are linear in the arm index. The arm
length increment is a result of that geometry, not a design value (the design order and increment are not stated).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, layer, params, path_polygon, region


@dataclass
class Star:
    poly: np.ndarray                                   # slab outline (chip um)
    tapers: list[np.ndarray] = field(default_factory=list)
    array: list[tuple[np.ndarray, float]] = field(default_factory=list)   # (port xy, outward heading deg)
    io: list[tuple[np.ndarray, float]] = field(default_factory=list)
    face: np.ndarray = field(default_factory=lambda: np.zeros(2))       # array-face centre (chip um)
    axis: float = 0.0                                                   # star axis, deg (toward the arms)


def _taper(p0: np.ndarray, u: np.ndarray, length: float, w0: float, w1: float, back: float = 0.1) -> np.ndarray:
    n = np.array([-u[1], u[0]])
    a = p0 - back * u
    b = p0 + length * u
    return np.array([a + n * w0 / 2, b + n * w1 / 2, b - n * w1 / 2, a - n * w0 / 2])


def star(centre: tuple[float, float], axis_deg: float, n_array: int, n_io: int) -> Star:
    p = params("awg")
    L, da, dio = float(p["slab_length_um"]), float(p["array_pitch_um"]), float(p["io_pitch_um"])
    lt, wt, w = float(p["taper_length_um"]), float(p["taper_width_um"]), float(params("waveguide")["width_um"])
    stub = float(p["io_stub_um"])
    F = np.array([-L, 0.0])
    alphas = [(m - (n_array - 1) / 2) * da / L for m in range(n_array)]
    rc = F + np.array([L / 2, 0.0])
    gammas = [(q - (n_io - 1) / 2) * dio / (L / 2) for q in range(n_io)]
    am = max(abs(a) for a in alphas) + wt / L
    gm = max(abs(g) for g in gammas) + 2 * wt / (L / 2)
    top = [F + L * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(-am, am, 121)]
    bot = [rc + (L / 2) * np.array([-math.cos(g), math.sin(g)]) for g in np.linspace(gm, -gm, 61)]
    a = math.radians(axis_deg)
    R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    off = np.asarray(centre, float) - R @ np.array([-L / 2, 0.0])

    def T(v: np.ndarray) -> np.ndarray:
        return (R @ np.asarray(v, float).T).T + off

    s = Star(poly=T(np.array(top + bot)), face=T(np.array([[0.0, 0.0]]))[0], axis=axis_deg % 360)
    for al in alphas:
        u = np.array([math.cos(al), math.sin(al)])
        p0 = F + L * u
        s.tapers.append(T(_taper(p0, u, lt, wt, w)))
        e = p0 + lt * u
        s.array.append((T(e), (math.degrees(al) + axis_deg) % 360))
    for g in gammas:
        p0 = rc + (L / 2) * np.array([-math.cos(g), math.sin(g)])
        u = p0 / np.hypot(*p0)                          # away from the array-face centre
        s.tapers.append(T(_taper(p0, u, lt, wt, w)))
        s0 = p0 + lt * u
        s.tapers.append(T(_taper(s0, u, stub, w, w, back=0.0)))
        s.io.append((T(s0 + stub * u), (math.degrees(math.atan2(u[1], u[0])) + axis_deg) % 360))
    return s


def _ray_cross(p: np.ndarray, hp: float, q: np.ndarray, hq: float) -> np.ndarray:
    u = np.array([math.cos(math.radians(hp)), math.sin(math.radians(hp))])
    v = np.array([math.cos(math.radians(hq)), math.sin(math.radians(hq))])
    M = np.column_stack([u, -v])
    t, _ = np.linalg.solve(M, q - p)
    if t <= 0:
        raise euler.CornerFit(0)
    return p + t * u


def _u(h: float) -> np.ndarray:
    return np.array([math.cos(math.radians(h)), math.sin(math.radians(h))])


def _turn(h0: float, h1: float) -> float:
    return (h1 - h0 + 180) % 360 - 180


def _leg(s: Star, m: int) -> tuple[np.ndarray, float]:
    """Parallel leg of array port m: a line along the star axis, offset (m - (n - 1) / 2) leg_pitch_um across it."""
    lp = float(params("awg")["leg_pitch_um"])
    n = len(s.array)
    nrm = _u(s.axis + 90.0)
    return s.face + (m - (n - 1) / 2) * lp * nrm, s.axis


def arm_points(si: Star, so: Star, i: int) -> tuple[np.ndarray, list[float]]:
    """Corner polyline of arm i (input array port i, output array port n - 1 - i): the radial port ray, a fan-in corner
    onto the arm's parallel leg, the apex corner where the two legs meet, the fan-out corner, the output port.
    Returns the points and the turn (deg) at each of the three corners."""
    n = len(si.array)
    a, b = si.array[i], so.array[n - 1 - i]
    qa, ha = _leg(si, i)
    qb, hb = _leg(so, n - 1 - i)
    Ka = _ray_cross(a[0], a[1], qa, ha) if abs(_turn(a[1], ha)) > 1e-6 else a[0] + 1e-3 * _u(ha)
    Kb = _ray_cross(b[0], b[1], qb, hb) if abs(_turn(b[1], hb)) > 1e-6 else b[0] + 1e-3 * _u(hb)
    M = _ray_cross(qa, ha, qb, hb)
    pts = np.array([a[0], Ka, M, Kb, b[0]])
    return pts, [_turn(a[1], ha), _turn(ha, hb + 180), _turn(hb + 180, b[1] + 180)]


def _fan_radius(pts: np.ndarray, turns: list[float], k: int) -> float:
    """Fan-in / fan-out radius at corner k (0 or 2): awg.fan_radius_um, or the largest that fits the port leg."""
    r = float(params("awg")["fan_radius_um"])
    seg = float(np.hypot(*(pts[1] - pts[0]))) if k == 0 else float(np.hypot(*(pts[4] - pts[3])))
    e = euler.enclosure(1.0, turns[k]) if abs(turns[k]) > 1e-9 else 0.0
    return min(r, 0.995 * seg / e) if e > 0 else r


def _apex_room(pts: np.ndarray, turns: list[float], rk: tuple[float, float]) -> float:
    """Largest apex radius that fits between the fan corners' bends."""
    e0 = rk[0] * euler.enclosure(1.0, turns[0]) if abs(turns[0]) > 1e-9 else 0.0
    e2 = rk[1] * euler.enclosure(1.0, turns[2]) if abs(turns[2]) > 1e-9 else 0.0
    leg = min(float(np.hypot(*(pts[2] - pts[1]))) - e0, float(np.hypot(*(pts[3] - pts[2]))) - e2)
    if leg <= 0:
        raise euler.CornerFit(1)
    return 0.995 * leg / euler.enclosure(1.0, turns[1])


def arm_line(si: Star, so: Star, i: int, radius: float | None) -> tuple[np.ndarray, list[float]]:
    """Centre line of arm i with apex radius `radius` (None: the largest that fits); returns it and its 3 radii."""
    pts, turns = arm_points(si, so, i)
    rk = (_fan_radius(pts, turns, 0), _fan_radius(pts, turns, 2))
    ra = _apex_room(pts, turns, rk) if radius is None else radius
    radii = [rk[0], ra, rk[1]]
    return euler.smooth(pts, radii), radii


def _apex_radius(si: Star, so: Star, i: int, target_y: float, r_lo: float) -> float:
    """Apex radius whose arm reaches its highest point at target_y (um). Raises when no radius between r_lo and the
    largest that fits reaches it."""
    hi = arm_line(si, so, i, None)[1][1]
    lo = r_lo
    y_hi, y_lo = arm_line(si, so, i, hi)[0][:, 1].max(), arm_line(si, so, i, lo)[0][:, 1].max()
    if not (y_hi <= target_y <= y_lo):
        raise ValueError(f"outer arch apex {target_y:.0f} um outside {y_hi:.0f}-{y_lo:.0f} um "
                         f"(apex radius {lo:.0f}-{hi:.0f} um)")
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if arm_line(si, so, i, mid)[0][:, 1].max() > target_y:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _stars(in_star: dict, out_star: dict, d: float, n_arms: int, n_in: int, n_out: int) -> tuple[Star, Star]:
    return (star(in_star["centre"], in_star["axis_deg"] + d, n_arms, n_in),
            star(out_star["centre"], out_star["axis_deg"] - d, n_arms, n_out))


def fit_axes(in_star: dict, out_star: dict, n_arms: int, n_in: int, n_out: int, apex_inner_y: float,
             max_dev: float) -> float:
    """Common tilt d (deg): input axis + d, output axis - d, such that the innermost arm, with the largest apex radius
    that fits, peaks at apex_inner_y. Raises when |d| would exceed max_dev (the reading tolerance)."""
    def apex(d: float) -> float:
        si, so = _stars(in_star, out_star, d, n_arms, n_in, n_out)
        try:
            return float(arm_line(si, so, n_arms - 1, None)[0][:, 1].max())
        except euler.CornerFit:                            # legs (nearly) parallel: the arch is lower than any target
            return -math.inf
    lo, hi = -max_dev, max_dev
    if not (apex(hi) <= apex_inner_y <= apex(lo)):
        raise ValueError(f"inner arch apex {apex_inner_y:.0f} um not reachable within +-{max_dev} deg "
                         f"({apex(hi):.0f}-{apex(lo):.0f} um)")
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if apex(mid) > apex_inner_y:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def awg(name: str, in_star: dict, out_star: dict, apex_inner_y: float, apex_outer_y: float, n_out: int) -> gf.Component:
    """AWG cell `name` in chip coordinates. in_star / out_star: {centre: (x, y) um, axis_deg}. apex_*: y (um) of the
    inner / outer arm apex. Children: <name>_star_in, <name>_star_out (slab cells; ports o1.. I/O face top-down, then
    the array ports counter-clockwise) and <name>_arm01.. (one cell per arm, ports o1 input end, o2 output end), so
    the checks see each arm as a sibling of the others and of the stars. Ports: o1..o<n_in> input-star I/O, then
    output-star I/O, each face ordered from the top of the picture down."""
    p = params("awg")
    n_arms, n_in = int(p["n_arms"]), int(p["n_in"])
    w = float(params("waveguide")["width_um"])
    r_min = float(params("waveguide")["min_radius_um"])
    d = fit_axes(in_star, out_star, n_arms, n_in, n_out, apex_inner_y, float(p["axis_fit_max_deg"]))
    si, so = _stars(in_star, out_star, d, n_arms, n_in, n_out)
    c = gf.Component(name=name)
    io_ports: list[tuple[np.ndarray, float]] = []
    for tag, s in (("in", si), ("out", so)):
        sc = gf.Component(name=f"{name}_star_{tag}")
        add_region(sc, region([s.poly] + s.tapers), "WG")
        io = sorted(s.io, key=lambda t: -float(t[0][1]))
        for k, (xy, h) in enumerate(io + s.array, start=1):
            sc.add_port(f"o{k}", center=tuple(xy), width=w, orientation=h % 360, layer=layer("WG"))
        c.add_ref(sc, name=f"{name}_star_{tag}")
        io_ports += io
    # radii: innermost arm (largest input-side index) at the largest apex radius that fits; outermost arm fitted to
    # the outer apex; linear in between, each capped by what fits
    r_in = arm_line(si, so, n_arms - 1, None)[1][1]
    r_out = _apex_radius(si, so, 0, apex_outer_y, r_min)
    lengths, rmins = [], []
    for i in range(n_arms):
        r = r_out + (r_in - r_out) * i / (n_arms - 1)
        C, radii = arm_line(si, so, i, min(r, arm_line(si, so, i, None)[1][1]))
        if min(radii) < r_min:
            raise ValueError(f"{name} arm {i + 1}: radius {min(radii):.0f} um below the minimum {r_min:.0f} um")
        ac = gf.Component(name=f"{name}_arm{i + 1:02d}")
        add_region(ac, region([path_polygon(C, w)]), "WG")
        h0 = math.degrees(math.atan2(*(C[0] - C[1])[::-1]))
        h1 = math.degrees(math.atan2(*(C[-1] - C[-2])[::-1]))
        ac.add_port("o1", center=tuple(C[0]), width=w, orientation=h0 % 360, layer=layer("WG"))
        ac.add_port("o2", center=tuple(C[-1]), width=w, orientation=h1 % 360, layer=layer("WG"))
        ac.info["min_bend_radius"] = round(float(min(radii)), 3)
        c.add_ref(ac, name=f"{name}_arm{i + 1:02d}")
        lengths.append(float(np.hypot(*np.diff(C, axis=0).T).sum()))
        rmins.append(min(radii))
    for k, (xy, h) in enumerate(io_ports, start=1):
        c.add_port(f"o{k}", center=tuple(xy), width=w, orientation=h % 360, layer=layer("WG"))
    dl = np.diff(lengths)
    c.info["n_arms"] = n_arms
    c.info["axes_deg"] = [round(float(in_star["axis_deg"] + d), 2), round(float(out_star["axis_deg"] - d), 2)]
    c.info["apex_radius_um"] = [round(float(r_out), 1), round(float(r_in), 1)]
    c.info["min_bend_radius_um"] = round(float(min(rmins)), 1)
    c.info["arm_length_um"] = [round(float(min(lengths)), 1), round(float(max(lengths)), 1)]
    c.info["arm_length_increment_um"] = [round(float(dl.min()), 3), round(float(dl.max()), 3)]
    return c
