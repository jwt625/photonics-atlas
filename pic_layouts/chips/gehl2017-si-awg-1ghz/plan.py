"""Geometry plan of the Gehl 2017 1 GHz silicon AWG, in GDS um, for a given picture scale s (um / px).

Sources: config/placement.yaml (picture anchors in ALIGNED px), config/cells.yaml (cell dimensions, um), scale.yaml
(rotation_deg, image size). Frame: the aligned px are the raw picture rotated by rotation_deg about its centre, so
x_um = x * s, y_um = (1156 - y) * s; every bbox written for the picture goes back to raw px through chipcfg.Frame.

Arm k = 0 (top row, longest) .. 34 (bottom row, shortest); the paper's arm number n = 35 - k.
Arm path (one continuous waveguide): input star array port -> fan -> left lane (up) -> run along the switchback top
level -> left switchback (17 passes, 16 circular 180 deg turns, entering at its top-left, leaving at its bottom-right)
-> left slab taper -> rib with the phase shifter -> right slab taper -> right switchback (entering bottom-left,
leaving top-right) -> run -> right lane (down) -> fan -> output star array port.
Switchbacks: inner ends on the measured column edge of their own row; outer edges on the measured stairs, then
corrected per arm so the arm lengths are exactly L_k = L_0 - k dL (the length increment is in the straight sections
of the switchbacks, p.4); half of the correction on each side (a wider switchback shortens its run by the same amount,
so each um of width adds 16 um of path per side).
Length solve: L_0 and dL are the least-squares line through the measured-stair lengths under one end condition: the
shortest right switchback (arm 34, the callout of inset (d)) keeps the 126.3 um outer extent of inset (d).
Scale: solve_scale() finds s such that this L_0 equals the stated longest path, 17.4 cm (p.5).

d.c. wiring (wiring(), wedges()): each phase shifter's signal (left lead e1) and ground (return trace e2 side) run
along its own row to the column edge the row metal shows (rows 0-17 east, 18-34 west) and ends there. The four wedges
are split into one sector per pad, each ending in its pad's riser. The paths between the column edges and the wedges
and the two common ground traces are not resolved on the picture: withheld (netlist withheld parts join the nets).

CLI (repository root):
    uv run python -m pic_layouts.chips.gehl2017-si-awg-1ghz.plan [--solve-scale] [--s S]
"""

from __future__ import annotations

import argparse
import functools
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import yaml

from pic_layouts.harness.chipcfg import Frame

from .cells import euler

CHIP = Path(__file__).resolve().parent
H_PX = 1156.0
N = 35
L0_STATED_UM = 174000.0          # [paper: p.5 the longest path length on this chip is approximately 17.4 cm]
INSET_D_UM = 126.3               # [measured: inset (d) p.3 at 0.7042 um/px, outer extent of the shortest switchback]
WEDGES = ("top_left", "top_right", "bottom_left", "bottom_right")


@functools.cache
def _cfg(name: str) -> dict:
    return yaml.safe_load((CHIP / "config" / name).read_text(encoding="utf-8"))


def placement() -> dict:
    return _cfg("placement.yaml")


def cells() -> dict:
    return _cfg("cells.yaml")


def star_geometry(st: dict, wg: dict):
    """Star coupler ports (local star frame: array-face centre at the origin, array side north, focal point (0, -L)).
    Returns (array [(xy, angle deg)] at the taper ends, left to right; io [(centre line from the taper end to the open
    end, min radius)], left to right). The I/O guides leave their tapers radially, curve outwards and turn parallel
    (south) at `io_out_pitch_um` from `io_parallel_um` below the I/O face [measured: inset (c)]."""
    n_array, n_io = int(st["n_array"]), int(st["n_io"])
    L, d_a, d_io = float(st["slab_length_um"]), float(st["array_pitch_um"]), float(st["io_pitch_um"])
    taper = float(st["taper_length_um"])
    F = np.array([0.0, -L])
    arr = []
    for m in range(n_array):
        a = (m - (n_array - 1) / 2) * d_a / L
        u = np.array([math.sin(a), math.cos(a)])
        arr.append((F + L * u + taper * u, math.degrees(math.atan2(u[1], u[0]))))
    rc = F + np.array([0.0, L / 2])
    io = []
    po, ypar, tail = float(st["io_out_pitch_um"]), float(st["io_parallel_um"]), float(st["io_tail_um"])
    r_io, r_min = float(st["io_radius_um"]), float(wg["min_radius_um"])
    for q in range(n_io):
        g = (q - (n_io - 1) / 2) * d_io / (L / 2)
        p0 = rc + (L / 2) * np.array([math.sin(g), -math.cos(g)])
        u = p0 / np.hypot(*p0)
        s0 = p0 + taper * u
        xq = (q - (n_io - 1) / 2) * po
        pts = _clean([s0, s0 + 10.0 * u, (xq, -L - ypar), (xq, -L - ypar - tail)])
        C, radii = euler.fit_radii(pts, r_io, r_min)
        io.append((C, min(radii) if radii else math.inf))
    return arr, io


def _clean(pts: list) -> np.ndarray:
    """Drop repeated and collinear points."""
    a = [np.asarray(pts[0], float)]
    for q in pts[1:]:
        q = np.asarray(q, float)
        if np.hypot(*(q - a[-1])) > 1e-6:
            a.append(q)
    out = [a[0]]
    for i in range(1, len(a) - 1):
        u, v = a[i] - out[-1], a[i + 1] - a[i]
        if abs(u[0] * v[1] - u[1] * v[0]) > 1e-9 * np.hypot(*u) * np.hypot(*v):
            out.append(a[i])
    out.append(a[-1])
    return np.array(out)


def _length(C: np.ndarray) -> float:
    return float(np.hypot(*np.diff(C, axis=0).T).sum())


@dataclass
class Arm:
    k: int
    n: int                       # paper arm number (35 - k)
    y_rib: float
    y_top: float
    x_il: float                  # inner ends of the left / right switchbacks: column edges of this row (um)
    x_ir: float
    xs_l_meas: float             # outer edge of the left switchback, measured stair (um)
    xs_r_meas: float
    w_l: float = 0.0             # straight-pass length of the left / right switchback (um)
    w_r: float = 0.0
    lane_l: float = 0.0
    lane_r: float = 0.0
    m_in: int = 0                # array port index on the input / output star (left to right)
    m_out: int = 0
    x_ps: float = 0.0            # phase-shifter origin (left contact column), um
    ps_rot: bool = False         # True: mirrored about the waveguide (top group, leads north)
    ps_step_px: float = 0.0
    ps_clamp_um: float = 0.0
    route_in: np.ndarray = field(default_factory=lambda: np.zeros((0, 2)))
    route_out: np.ndarray = field(default_factory=lambda: np.zeros((0, 2)))
    rin_min: float = math.inf
    rout_min: float = math.inf
    length: float = 0.0


@dataclass
class Wedge:
    """One metal wedge in a local frame: x' = sx * x, v = sy * (y - yb) (base at v = 0, pads at v > 0, apex A at
    smaller x' than the inner corner K, outer vertex O at the largest x'). Outer edge: the measured line from A to
    where it meets the base (OL), or, with a tail, to the tail height and then along the tail to its end."""
    name: str
    row: str                     # top / bottom pad row
    side: str                    # L / R: column edge whose bundle enters the wedge
    sx: float
    sy: float
    yb: float
    K: np.ndarray
    OL: np.ndarray               # outer-edge line on the base
    A: np.ndarray
    v_pad: float                 # inner edge of the pad row
    tail_x: float | None = None  # x' of the tail end (None: no tail)
    tail_v: float = 0.0
    nets: list = field(default_factory=list)      # [(net, pad index 0-based)], apex -> outer
    slots: list = field(default_factory=list)     # x' of each net's sector neck on the base
    tops: list = field(default_factory=list)      # riser x' interval at the pad
    feet: list = field(default_factory=list)      # riser x' interval on the outer edge
    beta: list = field(default_factory=list)      # x' of the sector boundaries on the base (0..n)
    omega: list = field(default_factory=list)     # (x', v) of the sector boundaries on the outer edge (0..n)
    h: list = field(default_factory=list)         # neck height of each boundary (0..n; 0 and n unused)

    @property
    def outer(self) -> np.ndarray:
        return np.array([self.tail_x, 0.0]) if self.tail_x is not None else self.OL

    def gds(self, x: float, v: float) -> np.ndarray:
        return np.array([self.sx * x, self.yb + self.sy * v])

    def v_line(self, x: float) -> float:
        return float(self.A[1] + (self.OL[1] - self.A[1]) * (x - self.A[0]) / (self.OL[0] - self.A[0]))

    def v_out(self, x: float) -> float:
        v = self.v_line(x)
        if self.tail_x is not None and x <= self.tail_x:
            v = max(v, self.tail_v)
        return v

    def outer_vertices(self) -> list[np.ndarray]:
        """Corners of the outer edge from A to O."""
        pts = [self.A]
        if self.tail_x is not None:
            xt = self.A[0] + (self.tail_v - self.A[1]) * (self.OL[0] - self.A[0]) / (self.OL[1] - self.A[1])
            if xt >= self.tail_x:
                raise ValueError(f"{self.name}: tail end {self.tail_x:.1f} short of the edge line ({xt:.1f})")
            pts += [np.array([xt, self.tail_v]), np.array([self.tail_x, self.tail_v])]
        return [*pts, self.outer]

    def outer_between(self, x0: float, x1: float) -> list[tuple[float, float]]:
        """Outer-edge corners strictly between x' = x0 and x1, ordered from x0 to x1."""
        lo, hi = min(x0, x1), max(x0, x1)
        c = [tuple(q) for q in self.outer_vertices() if lo + 1e-9 < q[0] < hi - 1e-9]
        return c if x0 < x1 else c[::-1]

    def boundary(self, i: int) -> list[tuple[float, float]]:
        """Boundary i (1..n-1) from the base to the outer edge: vertical neck at beta_i up to h_i, then a straight
        line to omega_i (sector towards the apex), or level at h_i to below omega_i and up to it (towards O)."""
        b, h, (xo, vo) = self.beta[i], self.h[i], self.omega[i]
        pts = [(b, 0.0), (b, h)]
        if xo > b and vo > h + 2.0:
            pts.append((xo, h))
        pts.append((xo, vo))
        return pts

    def sector(self, i: int) -> np.ndarray:
        """Region of net i (local), unshrunk: base [beta_i, beta_i+1], boundaries i and i+1, outer edge."""
        n = len(self.nets)
        pts = [(self.beta[i], 0.0), (self.beta[i + 1], 0.0)]
        x_hi = self.outer[0]
        if i + 1 < n:
            pts += self.boundary(i + 1)[1:]
            x_hi = self.omega[i + 1][0]
        x_lo = self.omega[i][0]
        if i + 1 < n:
            pts += self.outer_between(x_hi, x_lo)
        else:                                            # from O back along the tail and the edge line
            pts += [tuple(q) for q in self.outer_vertices()[:-1] if q[0] > x_lo + 1e-9][::-1]
        if i > 0:
            pts += self.boundary(i)[::-1][:-1]
        else:
            pts.append(tuple(self.A))
        return np.array(pts, float)

    def riser(self, i: int, n_s: int = 9) -> np.ndarray:
        """Pad-width lead of net i from 2 um inside its pad to 3 um past the outer edge (or the tail top)."""
        t0, t1 = self.tops[i]
        f0, f1 = self.feet[i]
        xs = np.linspace(f1, f0, n_s)
        bot = [(x, max(self.v_line(x), self.tail_v) - 3.0) for x in xs]
        return np.array([(t0, self.v_pad + 2.0), (t1, self.v_pad + 2.0), *bot], float)

    def to_gds(self, P: np.ndarray) -> np.ndarray:
        return np.column_stack([self.sx * P[:, 0], self.yb + self.sy * P[:, 1]])


class Plan:
    def __init__(self, s: float, correct: bool = True) -> None:
        self.s = float(s)
        P, C = placement(), cells()
        self.P, self.C = P, C
        sc = _cfg("scale.yaml")
        self.frame = Frame(self.s, float(sc["image_px"]["width"]), float(sc["image_px"]["height"]),
                           float(sc.get("rotation_deg", 0.0)))
        wg, sb, rib, ps, st = C["waveguide"], C["switchback"], C["rib"], C["phase_shifter"], C["star"]
        self.w = float(wg["width_um"])
        self.wb = float(wg["bend_width_um"])
        self.r = float(sb["radius_um"])
        self.turns = int(sb["turns"])
        self.pitch_sb = 2 * self.r
        self.edge = self.r + self.wb / 2                       # inner end / outer edge to the pass tangent
        self.taper = float(rib["taper_um"])
        self.ps_ext = [float(v) for v in ps["extent_um"]]
        self.L_fpr = float(st["slab_length_um"])
        self.star_arr_local, self.star_io_local = star_geometry(st, wg)
        rows, ce = P["rows"], P["column_edges"]
        sl, sr = P["stairs"]["left"], P["stairs"]["right"]
        self.arms: list[Arm] = []
        for k in range(N):
            yp = rows["y0_px"] + rows["pitch_px"] * k
            y_rib = round(self.Y(yp), 3)
            self.arms.append(Arm(
                k=k, n=N - k, y_rib=y_rib, y_top=y_rib + self.turns * self.pitch_sb,
                x_il=round(self.X(ce["left"]["x0_px"] + ce["left"]["slope_px"] * k), 3),     # 1 nm grid: cells abut
                x_ir=round(self.X(ce["right"]["x0_px"] + ce["right"]["slope_px"] * k), 3),
                xs_l_meas=self.X(float(np.polyval(sl, k))), xs_r_meas=self.X(float(np.polyval(sr, k)))))
        lp = float(wg["lane_pitch_um"])
        xin, xout = self.X(P["lanes"]["input_x_px"]), self.X(P["lanes"]["output_x_px"])
        for a in self.arms:
            a.w_l = a.x_il - a.xs_l_meas - 2 * self.edge
            a.w_r = a.xs_r_meas - a.x_ir - 2 * self.edge
            a.lane_l = round(xin + lp * (a.k - (N - 1) / 2), 3)     # top arm outermost (left)
            a.lane_r = round(xout - lp * (a.k - (N - 1) / 2), 3)    # top arm outermost (right)
            a.m_in = a.k                                     # input star: arm 0 leftmost port
            a.m_out = N - 1 - a.k                            # output star: arm 0 rightmost port
        y_star = self.Y(float(P["star_out"]["y_px"])) + self.L_fpr / 2     # array-face centre
        self.star_in_xy = (round(xin, 3), round(y_star, 3))
        self.star_out_xy = (round(xout, 3), round(y_star, 3))
        self._phase_shifters()
        self._routes()
        for a in self.arms:
            a.length = self.arm_length(a)
        self._solve_lengths()
        if correct:
            for _ in range(3):
                for a in self.arms:
                    d = (self.target(a) - a.length) / (2 * self.turns)   # per side, um of width
                    a.w_l += d
                    a.w_r += d
                self._routes()
                for a in self.arms:
                    a.length = self.arm_length(a)
            for a in self.arms:                          # widths on the 1 nm grid (16 nm of length at most)
                a.w_l, a.w_r = round(a.w_l, 3), round(a.w_r, 3)
            self._routes()
            for a in self.arms:
                a.length = self.arm_length(a)
            err = max(abs(a.length - self.target(a)) for a in self.arms)
            self.length_err = err
            if err > 0.02:
                raise ValueError(f"arm length correction did not converge ({err:.4f} um)")

    # frame (aligned px <-> GDS um; raw picture px through chipcfg.Frame)
    def X(self, xpx: float) -> float:
        return float(xpx) * self.s

    def Y(self, ypx: float) -> float:
        return (H_PX - float(ypx)) * self.s

    def xpx(self, x: float) -> float:
        return x / self.s

    def ypx(self, y: float) -> float:
        return H_PX - y / self.s

    def bbox_px(self, x0: float, y0: float, x1: float, y1: float) -> list[float]:
        """GDS um box -> raw picture px box [x0, y0, x1, y1] (1 decimal)."""
        b = self.frame.bbox_um_to_px((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))
        return [round(float(v), 1) for v in b]

    def raw_px(self, x: float, y: float) -> tuple[float, float]:
        q = self.frame.um_to_px(x, y)
        return round(float(q[0]), 1), round(float(q[1]), 1)

    # length solve
    def _solve_lengths(self) -> None:
        """L_0, dL: least squares through the measured-stair lengths with the end condition that arm 34 ends with the
        inset (d) right switchback (its correction, half per side, sets its target length)."""
        a34 = self.arms[-1]
        d34 = (INSET_D_UM - 2 * self.edge) - a34.w_r
        t34 = a34.length + 2 * self.turns * d34
        k = np.arange(N)
        Ls = np.array([a.length for a in self.arms])
        u = (N - 1) - k
        self.dL = float(np.sum(u * (Ls - t34)) / np.sum(u * u))
        self.L0_fit = t34 + (N - 1) * self.dL
        self.meas_lengths = Ls.copy()

    def target(self, a: Arm) -> float:
        return self.L0_fit - a.k * self.dL

    # switchback anchors
    def sb_l_o1(self, a: Arm) -> np.ndarray:
        return np.array([a.x_il - self.edge - a.w_l, a.y_top])

    def sb_r_o2(self, a: Arm) -> np.ndarray:
        return np.array([a.x_ir + self.edge + a.w_r, a.y_top])

    def sb_length(self, W: float) -> float:
        return self.edge + (self.turns + 1) * W + self.turns * math.pi * self.r

    def star_port(self, side: str, m: int) -> tuple[np.ndarray, float]:
        ox, oy = self.star_in_xy if side == "in" else self.star_out_xy
        xy, ang = self.star_arr_local[m]
        return np.array([ox + xy[0], oy + xy[1]]), ang

    def _fan(self, side: str, a: Arm) -> tuple[list, list]:
        """Waypoints star port -> lane top, and the corner radii: radial straight, outward flare, vertical lane
        [measured: inset (c)]; arms whose row lies below the fan end turn into their run straight from the flare."""
        st, wg = self.C["star"], self.C["waveguide"]
        m = a.m_in if side == "in" else a.m_out
        p0, ang = self.star_port(side, m)
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        lane = a.lane_l if side == "in" else a.lane_r
        oy = (self.star_in_xy if side == "in" else self.star_out_xy)[1]
        y_v = oy + float(st["fan_vertical_um"])
        rf, rr = float(st["fan_radius_um"]), float(wg["route_radius_um"])
        p1 = p0 + float(st["fan_radial_um"]) * u
        if y_v + 10.0 < a.y_top:                         # the bend radii shrink where the lane is short
            return [p0, p1, (lane, y_v), (lane, a.y_top)], [rf, rf, rr]
        return [p0, p1, (lane, a.y_top)], [rf, rr]

    @staticmethod
    def _fit(pts: list, radii: list[float], r_min: float) -> tuple[np.ndarray, float]:
        """Euler-smoothed centre line through the waypoints (radius per interior corner; straight-through corners
        dropped with their radius) and its smallest bend radius."""
        P = [np.asarray(q, float) for q in pts]
        keep, rk = [P[0]], []
        for i in range(1, len(P) - 1):
            u, v = P[i] - keep[-1], P[i + 1] - P[i]
            if np.hypot(*u) < 1e-6:
                continue
            if abs(u[0] * v[1] - u[1] * v[0]) > 1e-9 * np.hypot(*u) * max(np.hypot(*v), 1e-12):
                keep.append(P[i])
                rk.append(radii[i - 1])
        keep.append(P[-1])
        C, rr = euler.fit_radii(np.array(keep), rk, r_min)
        return C, (min(rr) if rr else math.inf)

    def _routes(self) -> None:
        r_min = float(self.C["waveguide"]["min_radius_um"])
        for a in self.arms:
            pts, radii = self._fan("in", a)
            a.route_in, a.rin_min = self._fit([*pts, self.sb_l_o1(a)], radii, r_min)
            pts, radii = self._fan("out", a)
            a.route_out, a.rout_min = self._fit([self.sb_r_o2(a), *pts[::-1]], radii[::-1], r_min)

    def arm_length(self, a: Arm) -> float:
        return (_length(a.route_in) + self.sb_length(a.w_l) + (a.x_ir - a.x_il) + self.sb_length(a.w_r)
                + _length(a.route_out))

    # phase shifters
    def _phase_shifters(self) -> None:
        """Origins from the measured steps. Bottom group (k 18-34, as inset (b), leads south): the step is the east
        end of the metal (right lead edge). Top group (k 0-17, mirrored about the waveguide, leads north): the step is
        the west end (left lead edge). Clamp: the doped strips must lie on the full slab, past the slab tapers."""
        g, ps = self.P["ps_steps"], self.C["phase_shifter"]
        hw = float(ps["lead_width_um"]) / 2
        west = float(ps["lead_left_x_um"]) - hw
        east = float(ps["lead_right_x_um"]) + hw
        for a in self.arms:
            top = a.k <= g["top"]["rows"][1]
            e = g["top"] if top else g["bottom"]
            j = a.k if top else a.k - g["bottom"]["rows"][0]
            a.ps_step_px = float(e["x0_px"] + e["slope_px"] * j)
            x = self.X(a.ps_step_px) - (west if top else east)
            a.ps_rot = top
            h0, h1 = x + self.ps_ext[0], x + self.ps_ext[1]      # the doped section, with its slab
            shift = max(0.0, a.x_il + self.taper - h0) - max(0.0, h1 - (a.x_ir - self.taper))
            a.ps_clamp_um = shift
            a.x_ps = round(x + shift, 3)

    def ps_faces(self, a: Arm) -> tuple[float, float]:
        """GDS x of the west and east optical faces of the phase-shifter cell of arm a."""
        return a.x_ps + self.ps_ext[0], a.x_ps + self.ps_ext[1]

    def lead_um(self, a: Arm) -> float:
        """Lead length below the core of arm a's phase shifter: the inset (b) length (cells.yaml port_y_um), or
        wedge_clear_um short of a wedge base on the lead side that overlaps the leads in x (rows 0 and 34)."""
        ps = self.C["phase_shifter"]
        L, clr, hw = -float(ps["port_y_um"]), float(ps["wedge_clear_um"]), float(ps["lead_width_um"]) / 2
        x0, x1 = a.x_ps + float(ps["lead_left_x_um"]) - hw, a.x_ps + float(ps["lead_right_x_um"]) + hw
        for w in self.wedges.values():
            xa, xb = sorted(float(w.gds(float(v), 0.0)[0]) for v in (w.K[0], w.outer[0]))
            if xb < x0 - clr or xa > x1 + clr:
                continue
            d = (w.yb - a.y_rib) if a.ps_rot else (a.y_rib - w.yb)      # base distance on the lead side
            if d > 0:
                L = min(L, d - clr)
        return round(L, 3)

    def ps_port(self, a: Arm, which: str) -> np.ndarray:
        """Electrical port of the phase shifter at its lead end, GDS um: e1 left lead, e2 right lead (the top group is
        mirrored about the waveguide, so its leads point north)."""
        ps = self.C["phase_shifter"]
        lx = float(ps["lead_left_x_um"] if which == "e1" else ps["lead_right_x_um"])
        ly = self.lead_um(a)
        return np.array([a.x_ps + lx, a.y_rib + ly if a.ps_rot else a.y_rib - ly])

    def run_start_x(self, a: Arm) -> float:
        """GDS x where the row runs of arm a start: run_clear_um beyond the inset (b) window, on the run side (east
        for rows 0-17, west for rows 18-34); the lead-to-run joints inside are withheld."""
        ps = self.C["phase_shifter"]
        x0, x1 = (float(v) for v in ps["inset_window_x_um"])
        c = float(ps["run_clear_um"])
        return round(a.x_ps + (x1 + c if a.ps_rot else x0 - c), 3)

    @staticmethod
    def sig_port(a: Arm) -> str:
        """Signal lead: the left lead (e1) in both groups; the ground side is the return trace and the right lead
        (e2), which the U-shaped band over the far side of the core joins."""
        return "e1"

    @staticmethod
    def gnd_port(a: Arm) -> str:
        return "e2"

    # d.c. wiring
    def tr(self) -> dict:
        return self.C["trace"]

    def x_gv(self, side: str) -> float:
        """x reference of the wedge sector necks beside a column edge (inside the column) [assumed]."""
        b = float(self.P["bundles"]["inset_um"])
        if side == "L":
            return round(float(np.mean([a.x_il for a in self.arms])) + b, 3)
        return round(float(np.mean([a.x_ir for a in self.arms])) - b, 3)

    def pad_centres(self, row: str) -> list[np.ndarray]:
        P, pc = self.P["pads"], self.C["pad"]
        ys = pc["top_y_px"] if row == "top" else pc["bottom_y_px"]
        yc = self.Y((ys[0] + ys[1]) / 2)
        return [np.array([self.X(x), yc]) for x in P[f"{row}_x_px"]]

    def pad_port(self, row: str, i: int) -> np.ndarray:
        pc = self.C["pad"]
        x = self.X(self.P["pads"][f"{row}_x_px"][i])
        return np.array([x, self.Y(pc["top_y_px"][1])]) if row == "top" else np.array([x, self.Y(pc["bottom_y_px"][0])])

    @staticmethod
    def net_side(v) -> str:
        """Column edge of a pad's net: right for rows 0-17 and their ground, left for rows 18-34 and theirs."""
        if isinstance(v, str):
            return "R" if v == "gnd_hi" else "L"
        return "R" if int(v) <= 17 else "L"

    def base_y(self, name: str) -> float:
        """GDS y of a wedge base: the measured base edge where placement.yaml gives one (base_y_px), else
        base_offset_um outside row 0 / row 34."""
        e = self.P["wedges"][name]
        if e.get("base_y_px") is not None:
            return self.Y(float(e["base_y_px"]))
        off = float(self.tr()["base_offset_um"])
        return self.arms[0].y_rib + off if name.startswith("top") else self.arms[-1].y_rib - off

    @functools.cached_property
    def wedges(self) -> dict[str, Wedge]:
        Pw, pads, pc, b = self.P["wedges"], self.P["pads"], self.C["pad"], self.P["bundles"]
        h0, dh = float(self.tr()["neck_um"]), float(self.tr()["neck_step_um"])
        pitch = float(b["pitch_um"])
        hw = float(pads["riser_half_width_px"]) * self.s
        out = {}
        for name in WEDGES:
            row = name.split("_")[0]
            e = Pw[name]
            yb = self.base_y(name)
            ybp = self.ypx(yb)
            (o0, o1), (i0, i1) = e["outer"], e["inner"]
            Kp, Op = ((ybp - i0) / i1, ybp), ((ybp - o0) / o1, ybp)
            tip = float(e["tip_x_px"])
            Ap = (tip, o0 + o1 * tip)
            Kg, Og, Ag = (np.array([self.X(x), self.Y(y)]) for x, y in (Kp, Op, Ap))
            sx = 1.0 if Ag[0] < Kg[0] else -1.0
            sy = 1.0 if row == "top" else -1.0
            loc = lambda q, sx=sx, sy=sy, yb=yb: np.array([sx * q[0], sy * (q[1] - yb)])  # noqa: E731
            side = "L" if "left" in name else "R"
            ypad = self.Y(pc["top_y_px"][1] if row == "top" else pc["bottom_y_px"][0])
            w = Wedge(name=name, row=row, side=side, sx=sx, sy=sy, yb=yb, K=loc(Kg), OL=loc(Og), A=loc(Ag),
                      v_pad=sy * (ypad - yb))
            w.tail_x, w.tail_v = sx * self.X(e["tail_x_px"]), float(Pw["tail_um"])
            mp, xs = pads[f"{row}_map"], pads[f"{row}_x_px"]
            mine = [(v, j) for j, v in enumerate(mp) if v is not None and self.net_side(v) == side]
            mine.sort(key=lambda t: sx * self.X(xs[t[1]]))
            xg = self.x_gv(side)
            # sector necks [assumed]: one pitch apart from the column edge outwards, and at least one pitch past the
            # inner corner K (a base moved onto its measured edge can put K beyond the column edge)
            shift = max(0.0, float(w.K[0]) + pitch - sx * (xg + pitch * (1 if side == "R" else -1)))
            for i, (v, j) in enumerate(mine):
                net = v if isinstance(v, str) else int(v)
                w.nets.append((net, j))
                xslot = xg + pitch * (i + 1) * (1 if side == "R" else -1)
                w.slots.append(sx * xslot + shift)
                xc = sx * self.X(xs[j])
                w.tops.append((xc - hw, xc + hw))
                w.feet.append((max(xc - hw, w.A[0]), max(xc - hw, w.A[0]) + 2 * hw))
            n = len(w.nets)
            gap = float(self.tr()["gap_um"])
            if n > 1 and w.feet[0][1] > w.feet[1][0] - 4 * gap:        # apex riser slanted onto the edge past A:
                w.feet[0] = (w.feet[0][0], w.feet[1][0] - 4 * gap)     # keep it clear of its neighbour
            for i in range(n - 1):
                if w.feet[i][1] > w.feet[i + 1][0] - 2 * gap:
                    raise ValueError(f"{name}: risers {i} and {i + 1} overlap on the outer edge")
            w.beta = [float(w.K[0])] + [(w.slots[i - 1] + w.slots[i]) / 2 for i in range(1, n)] + [float(w.outer[0])]
            om = [(w.feet[i - 1][1] + w.feet[i][0]) / 2 for i in range(1, n)]
            w.omega = [w.A.copy()] + [np.array([x, w.v_out(x)]) for x in om] + [w.outer.copy()]
            west = [i for i in range(1, n) if w.omega[i][0] < w.beta[i]]
            east = [i for i in range(1, n) if i not in west]
            w.h = [0.0] * (n + 1)
            for r, i in enumerate(west):
                w.h[i] = h0 + dh * r
            for r, i in enumerate(sorted(east, reverse=True)):
                w.h[i] = h0 + dh * r
            self._check_wedge(w)
            out[name] = w
        return out

    @staticmethod
    def _check_wedge(w: Wedge) -> None:
        n = len(w.nets)
        if not all(w.beta[i] < w.beta[i + 1] for i in range(n)):
            raise ValueError(f"{w.name}: slots not between the inner corner and the outer vertex: {w.beta}")
        xo = [float(q[0]) for q in w.omega]
        if not all(xo[i] < xo[i + 1] for i in range(n)):
            raise ValueError(f"{w.name}: riser feet out of order: {xo}")
        for i in range(1, n):                            # neck tops inside the triangle, under the outer edge
            if w.h[i] >= w.v_out(w.beta[i]) - 5:
                raise ValueError(f"{w.name}: neck {i} ({w.h[i]} um) does not fit under the outer edge")

    def wedge_of(self, net) -> tuple[Wedge, int]:
        for w in self.wedges.values():
            for i, (v, _j) in enumerate(w.nets):
                if v == net:
                    return w, i
        raise KeyError(net)

    def riser_label(self, net) -> tuple[float, float]:
        """Point on the riser of a net's pad, 4 um outside the pad edge (net label position)."""
        w, i = self.wedge_of(net)
        t0, t1 = w.tops[i]
        q = w.gds((t0 + t1) / 2, w.v_pad - 4.0)
        return float(q[0]), float(q[1])

    def edge_x(self, a: Arm) -> float:
        """Column edge where the row metal of arm a ends: east for rows 0-17, west for rows 18-34 (measured step
        direction)."""
        return a.x_ir if a.ps_rot else a.x_il

    def signal_traces(self) -> list[tuple[int, str, int, list[np.ndarray]]]:
        """(arm k, pad row, pad index, centre line of the signal row run: from beyond the inset (b) window to the
        column edge). The joint from the left lead to the run and the path on from the column edge to the wedge are
        withheld (not resolved)."""
        tr = self.tr()
        ys = float(tr["signal_offset_um"])
        out = []
        for a in self.arms:
            w, i = self.wedge_of(a.k)
            sgn = 1.0 if a.ps_rot else -1.0
            yr = a.y_rib + sgn * ys
            out.append((a.k, w.row, w.nets[i][1], [np.array([self.run_start_x(a), yr]),
                                                   np.array([self.edge_x(a), yr])]))
        return out

    def ground_runs(self, net: str) -> list[tuple[int, list[np.ndarray]]]:
        """(arm k, centre line of the ground run: on the return-trace side of the core, from beyond the inset (b)
        window to the column edge). The joint from the right lead to the run and the common ground trace beyond the
        column edge are withheld (not resolved)."""
        ps = self.C["phase_shifter"]
        hi = net == "gnd_hi"
        yo = float(ps["u_top_y_um"])
        out = []
        for a in self.arms:
            if a.ps_rot != hi:
                continue
            y = a.y_rib - yo if a.ps_rot else a.y_rib + yo
            out.append((a.k, [np.array([self.run_start_x(a), y]), np.array([self.edge_x(a), y])]))
        return out

    def wiring_nets(self) -> list:
        """Every wired net: arm indices k and the two ground names."""
        return [a.k for a in self.arms] + ["gnd_hi", "gnd_lo"]


def solve_scale(lo: float = 20.0, hi: float = 25.0) -> tuple[float, Plan]:
    """s such that the solved longest arm length L_0 equals 17.4 cm (bisection)."""
    f = lambda s: Plan(s, correct=False).L0_fit - L0_STATED_UM  # noqa: E731
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        raise ValueError(f"no root in [{lo}, {hi}]: {flo:.0f}, {fhi:.0f}")
    for _ in range(40):
        mid = (lo + hi) / 2
        fm = f(mid)
        if fm * flo > 0:
            lo, flo = mid, fm
        else:
            hi = mid
    s = (lo + hi) / 2
    return s, Plan(s)


def scale_for_length(L: float) -> float:
    lo, hi = 18.0, 27.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if Plan(mid, correct=False).L0_fit < L:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def report(p: Plan) -> None:
    c = 299792458.0
    print(f"s = {p.s:.4f} um/px; L_0 = {p.L0_fit / 1e4:.4f} cm, dL = {p.dL:.2f} um, shortest "
          f"{(p.L0_fit - 34 * p.dL) / 1e4:.4f} cm")
    res = p.meas_lengths - (p.L0_fit - np.arange(N) * p.dL)
    print(f"measured-stair arm lengths minus L_0 - k dL: rms {np.sqrt(np.mean(res ** 2)):.1f} um, max "
          f"{abs(res).max():.1f} um (arm k {int(np.argmax(abs(res)))}); per row (um): "
          + " ".join(f"{v:.0f}" for v in res))
    dl = [(a.xs_l_meas - (a.x_il - 2 * p.edge - a.w_l)) / p.s for a in p.arms]
    dr = [((a.x_ir + 2 * p.edge + a.w_r) - a.xs_r_meas) / p.s for a in p.arms]
    print(f"switchback outer edges moved by the correction (px): left rms {np.sqrt(np.mean(np.square(dl))):.2f} max "
          f"{max(map(abs, dl)):.2f}, right rms {np.sqrt(np.mean(np.square(dr))):.2f} max {max(map(abs, dr)):.2f}")
    for ng in (3.6, 3.7, 4.0, 4.2):
        print(f"   FSR = c / (n_g dL) = {c / (ng * p.dL * 1e-6) / 1e9:.2f} GHz at n_g {ng}")
    a34 = p.arms[-1]
    print(f"shortest right switchback outer extent {2 * p.edge + a34.w_r:.1f} um (inset (d): {INSET_D_UM} um), "
          f"W {a34.w_r:.1f} um; left {2 * p.edge + a34.w_l:.1f} um")
    print(f"route radii: in min {min(a.rin_min for a in p.arms):.2f}, out min {min(a.rout_min for a in p.arms):.2f} um")
    cl = [(a.k, round(a.ps_clamp_um / p.s, 2)) for a in p.arms if abs(a.ps_clamp_um) > 1e-9]
    print(f"phase-shifter clamps (px): {cl}")
    sin, sout = (f"({xy[0] / p.s:.2f}, {p.ypx(xy[1]):.2f})" for xy in (p.star_in_xy, p.star_out_xy))
    print(f"stars (array face centre, aligned px): in {sin}, out {sout}; FPR centre y "
          f"{p.ypx(p.star_out_xy[1] - p.L_fpr / 2):.1f} px")
    for w in p.wedges.values():
        print(f"wedge {w.name}: K {p.xpx(w.sx * w.K[0]):.1f} O {p.xpx(w.sx * w.outer[0]):.1f} A "
              f"({p.xpx(w.sx * w.A[0]):.1f}, {p.ypx(w.yb + w.sy * w.A[1]):.1f}) px; base y {p.ypx(w.yb):.2f} px; "
              f"nets {[v for v, _ in w.nets]}; necks {[round(v) for v in w.h[1:-1]]}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solve-scale", action="store_true")
    ap.add_argument("--s", type=float)
    a = ap.parse_args()
    if a.solve_scale:
        s, p = solve_scale()
        print(f"solved s = {s:.4f} um/px (L_0 = 17.4 cm)")
        for L in (170000.0, 173500.0, 174500.0, 178000.0):
            print(f"   L_0 = {L / 1e4:.2f} cm -> s = {scale_for_length(L):.4f}")
        report(p)
        return
    s = a.s if a.s else float(_cfg("scale.yaml")["um_per_px"])
    report(Plan(s))


if __name__ == "__main__":
    main()
