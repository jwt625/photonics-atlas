"""Placement plan of the Chen et al. 8 x 8 switch-and-select switch: every device, waveguide piece and metal line in
GDS um (shared by build.py and netlist_gen.py, so the netlist and the layout come from one geometry).

Topology [paper: p.2-3 Sec. 2, Fig. 1]: input I_u feeds the 1x8 unit in_u (seven 1x2 cells in three stages, Fig. 2(b));
its output k runs as network row r = 8 (u - 1) + k (rows from the top, 80 um pitch) east to a joint, turns south as
the vertical of output group O_k, and enters output unit out_k (an 8x1 unit, the 1x8 unit rotated) at its port
n = 9 - u. Output groups sit west to east O8..O1; inside a group the verticals are I8..I1 west to east, so the vertical
of path (u, k) is number 8 (8 - k) + (8 - u) from the west. A row crosses every vertical west of its joint that starts
above it; a vertical crosses every row below its joint that reaches past it. I1-O1 has no crossing and I1-O8 has 49 =
(N - 1)^2 (p.5-6), both checked here.

Joints [measured: Fig. 2(d)-(f)]: a plain joint (row taper, Euler 90 deg bend of the minimum radius, vertical taper)
where both free runs hold a 137 um taper and the bend; else a loop joint with 116 um tapers: the V-loop of Fig. 2(f)
(the row ends 20 um before the vertical, a curl above the row brings the vertical in from above) where the vertical
has one free pitch below its joint, and its mirror across the joint's diagonal (H-loop: the row runs past the
vertical, curls below and enters the vertical 20 um under the row) where the row has one free pitch.

Units [measured: Fig. 2(b)-(c)]: cells m1..m7 at 94 um pitch, m4 in the middle fed at its west-top port; m4 -> m3 and
m5 through east hairpins (stage 2 runs east to west), m3 -> m1 / m2 and m5 -> m7 / m6 through west hairpins (big and
nested small), stage-3 outputs through S-bends to the eight outputs at 80 um pitch, x 897 um, where the ridge
transition starts. The output units are the same drawing rotated by +90 deg (local +x north): the leads and the
bus sit north of the trench row and the ground bus south of it, as on Fig. 2(a) [assumed: rotation, not a mirror].

Metal [measured: Fig. 2(a)-(c)]: each heater's west contact goes to the unit column's ground bus, its east contact
along a lead to a lane of the wedge beside the trench column, along the bus to the pad rows, and up a feed between the
inner pads to its pad; pads are taken in bus order (the north-most bus lane peels off first), so no two lines cross.
Input side: 112 wires -> left wedge -> top bus (14 wires of the top unit turn west along a bar) -> 112 top pads; output
side: 112 wires -> bottom bus -> right wedge (the lowest 18 pads are fed by wires that turn south) -> 112 right pads.
Ground: one bus per side, to the top-left and the bottom-right ground pads [paper: p.4 two shared ground pads].
"""

from __future__ import annotations

import functools
import math
from dataclasses import dataclass, field

import numpy as np

from pic_layouts.harness import chipcfg

from ..cells import euler
from ..cells.common import params
from ..cells.wg import Pen, snap

N = 8
MZI_Y = {1: 282.0, 2: 188.0, 3: 94.0, 4: 0.0, 5: -94.0, 6: -188.0, 7: -282.0}  # x pitch fixed below from cells.yaml
# stage-3 port of each unit output n (input orientation): (cell, port)
OUT_PORT = {1: ("m1", "o3"), 2: ("m1", "o4"), 3: ("m2", "o3"), 4: ("m2", "o4"),
            5: ("m6", "o3"), 6: ("m6", "o4"), 7: ("m7", "o3"), 8: ("m7", "o4")}
# hairpins (input orientation, light from a to b): id suffix, a, b, side, reach key
LOOPS = [("lp43", ("m4", "o3"), ("m3", "o4"), "e", "loop_reach_right"),
         ("lp45", ("m4", "o4"), ("m5", "o3"), "e", "loop_reach_right"),
         ("lp31", ("m3", "o1"), ("m1", "o2"), "w", "loop_reach_big"),
         ("lp32", ("m3", "o2"), ("m2", "o1"), "w", "loop_reach_small"),
         ("lp57", ("m5", "o2"), ("m7", "o1"), "w", "loop_reach_big"),
         ("lp56", ("m5", "o1"), ("m6", "o2"), "w", "loop_reach_small")]
PORT_DY = {"o1": -1, "o2": 1, "o3": 1, "o4": -1}
PORT_SX = {"o1": -1, "o2": -1, "o3": 1, "o4": 1}


@dataclass
class Dev:
    id: str
    kind: str  # mzi | heater | crossing | taper | coupler | pad | gpad
    block: str
    xy: tuple[float, float]
    rot: float
    name: str
    src: str
    sub: str | None = None
    variant: tuple = ()  # cell parameters (heater lower, taper length, pad w/h/side)
    bbox: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)


@dataclass
class Wire:
    id: str
    block: str
    pts: np.ndarray  # absolute um
    h0: float
    h1: float
    rmin: float
    width: float
    slab: float
    a: tuple[str, str]
    b: tuple[str, str]
    name: str
    src: str
    cell: str  # route cell name (shared by equal shapes)
    sub: str | None = None


@dataclass
class Metal:
    id: str
    block: str
    lines: list[np.ndarray]  # absolute um polylines
    widths: list[float]
    net: str  # label name (qualified by block in the netlist)
    labels: list[tuple[float, float]]
    name: str
    src: str
    sub: str | None = None


@dataclass
class Plan:
    devs: dict[str, Dev] = field(default_factory=dict)
    wires: list[Wire] = field(default_factory=list)
    metal: list[Metal] = field(default_factory=list)
    econn: list[dict] = field(default_factory=list)  # electrical connections (from, to, net, source)
    paths: dict[tuple[int, int], dict] = field(default_factory=dict)  # (u, k) -> row, vertical, joint, crossings
    misc: dict = field(default_factory=dict)

    def add(self, d: Dev) -> None:
        if d.id in self.devs:
            raise ValueError(f"duplicate device {d.id}")
        self.devs[d.id] = d


def raw() -> dict:
    return chipcfg.active().load("placement.yaml")


GRID = 1e-3  # um, the GDS database unit: every plan coordinate is snapped to it at the source, so two cells that meet
# at a seam round to the same point (route cells are drawn relative to their first point, then placed)


def g(v: float) -> float:
    """Snap a coordinate (um) to the 1 nm grid."""
    return round(round(float(v) / GRID) * GRID, 3)


def P(x: float, y: float) -> np.ndarray:
    return np.array([g(v) for v in chipcfg.active().frame.px_to_um(x, y)], float)


def X(x_px: float) -> float:
    return g(P(x_px, 0.0)[0])


def Y(y_px: float) -> float:
    return g(P(0.0, y_px)[1])


def f90(r: float) -> float:
    """Footprint (equal x and y extent) of a 90 deg partial Euler bend of minimum radius r."""
    return float(euler.points(r, 90.0)[-1][0])


# ------------------------------------------------------------------------------------------------------------------
# frames
def unit_frames() -> dict[str, tuple[np.ndarray, float]]:
    """Block id -> (origin um, rotation deg) of the local unit frame (origin at the trench centre of m4)."""
    pl = raw()
    xs = float(params("unit")["out_pitch"])
    out: dict[str, tuple[np.ndarray, float]] = {}
    xt = X(pl["input"]["trench_x"])
    for u in range(1, N + 1):
        out[f"in{u}"] = (np.array([xt, g(row_y(8 * (u - 1) + 1) - 3.5 * xs)]), 0.0)
    yt = Y(pl["output"]["trench_y"])
    for k in range(1, N + 1):
        gi = 9 - k
        out[f"out{k}"] = (np.array([g(vert_x(8 * (gi - 1)) + 3.5 * xs), yt]), 90.0)
    return out


def row_y(r: int) -> float:
    return g(Y(raw()["network"]["row1_y"]) - float(params("unit")["out_pitch"]) * (r - 1))


def vert_x(n: int) -> float:
    return g(X(raw()["network"]["vert_x0"]) + float(params("unit")["out_pitch"]) * n)


def to_abs(fr: tuple[np.ndarray, float], pts: np.ndarray) -> np.ndarray:
    o, rot = fr
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    if abs(rot % 90) < 1e-9:  # quarter turns exactly (no 6e-17 residues off the grid)
        c, s = round(c), round(s)
    R = np.array([[c, -s], [s, c]])
    return np.asarray(pts, float) @ R.T + o


def port_local(cell: str, port: str) -> np.ndarray:
    p = params("mzi")
    return np.array([PORT_SX[port] * float(p["port_x"]), MZI_Y[int(cell[1])] + PORT_DY[port] * float(p["port_dy"])])


# ------------------------------------------------------------------------------------------------------------------
# unit routes (local frame, input orientation)
def loop_pts(a: tuple[str, str], b: tuple[str, str], side: str, reach: float) -> tuple[np.ndarray, float]:
    """Hairpin from port a to port b on one side: straight out, two 90 deg Euler bends (one 180 deg turn, the
    largest footprint that fits half the port separation), straight back."""
    A, B = port_local(*a), port_local(*b)
    d = B[1] - A[1]
    f = abs(d) / 2
    r = f / f90(1.0)
    h0 = 0.0 if side == "e" else 180.0
    turn = 90.0 if (d > 0) == (side == "e") else -90.0
    pen = Pen(A[0], A[1], h0)
    pen.straight(reach - f)
    pen.euler(turn, r)
    pen.euler(turn, r)
    pen.straight(reach - f)
    return snap(pen.array(), B), pen.rmin


def sbend_pts(n: int) -> tuple[np.ndarray, float]:
    """S-bend from the stage-3 port of output n to the unit output (out_x, (4.5 - n) pitch)."""
    u = params("unit")
    A = port_local(*OUT_PORT[n])
    B = np.array([float(u["out_x"]), (4.5 - n) * float(u["out_pitch"])])
    pen = Pen(A[0], A[1], 0.0)
    pen.sbend(B[0] - A[0], B[1] - A[1])
    return snap(pen.array(), B), pen.rmin


# ------------------------------------------------------------------------------------------------------------------
# network topology
def vert_index(u: int, k: int) -> int:
    return 8 * (8 - k) + (8 - u)


def row_index(u: int, k: int) -> int:
    return 8 * (u - 1) + k


def crossings() -> dict[tuple[int, int], list[tuple[int, int]]]:
    """Row path (u, k) -> paths (u', k') whose vertical it crosses, west to east."""
    out: dict[tuple[int, int], list[tuple[int, int]]] = {}
    paths = [(u, k) for u in range(1, N + 1) for k in range(1, N + 1)]
    for u, k in paths:
        r, n = row_index(u, k), vert_index(u, k)
        hits = [(u2, k2) for u2, k2 in paths if vert_index(u2, k2) < n and row_index(u2, k2) < r]
        out[(u, k)] = sorted(hits, key=lambda q: vert_index(*q))
    return out


def crossings_per_path() -> dict[tuple[int, int], int]:
    xs = crossings()
    nv: dict[tuple[int, int], int] = {q: 0 for q in xs}
    for hits in xs.values():
        for q in hits:
            nv[q] += 1
    return {q: len(xs[q]) + nv[q] for q in xs}


# ------------------------------------------------------------------------------------------------------------------
@functools.lru_cache(maxsize=1)
def _loop_turn() -> float:
    """Angle (deg) of the loop's first (left) turn that brings the end of the second (right) turn onto the vertical,
    loop_back east of the start."""
    j = params("joint")
    back, r1, r2 = (float(j[k]) for k in ("loop_back", "loop_r1", "loop_r2"))

    def end_x(th: float) -> float:
        pen = Pen(0.0, 0.0, 0.0).euler(th, r1).euler(-(th + 90.0), r2)
        return float(pen.xy[0]) - back

    lo, hi = 100.0, 200.0
    if end_x(lo) * end_x(hi) > 0:
        raise ValueError("loop joint: no first-turn angle puts the loop end on the vertical")
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if (end_x(mid) > 0) == (end_x(lo) > 0):
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def vloop_pts(xn: float, yr: float) -> tuple[np.ndarray, float, float]:
    """Loop joint of Fig. 2(f) [measured: fit to the loop centre line]: from the row end (xn - back, yr) heading
    east, one left Euler turn (the S-curve west, about 149 deg) and one right Euler turn (the loop, about 239 deg) that
    ends on the vertical (xn, yr + y_end) heading south; curvature-continuous, no straights. Returns points, minimum
    radius and y_end."""
    j = params("joint")
    back, r1, r2 = (float(j[k]) for k in ("loop_back", "loop_r1", "loop_r2"))
    th = _loop_turn()
    pen = Pen(xn - back, yr, 0.0).euler(th, r1).euler(-(th + 90.0), r2)
    Pt = pen.array()
    end = np.array([xn, g(Pt[-1][1])])
    return snap(Pt, end), pen.rmin, float(end[1] - yr)


@functools.lru_cache(maxsize=1)
def plan() -> Plan:
    pl = raw()
    xsec = params("xsection")
    un = params("unit")
    tp = params("taper")
    me = params("metal")
    hz = params("heater")
    pads = params("pads")
    w_rib, w_ridge, slab = float(xsec["rib_width"]), float(xsec["ridge_width"]), float(xsec["slab_margin"])
    r_min, r_route = float(xsec["bend_rmin"]), float(xsec["route_radius"])
    t_plain, t_loop = float(tp["plain_length"]), float(tp["loop_length"])
    t_start, t_loop_end, t_short = float(tp["start_length"]), float(tp["loop_end_length"]), float(tp["short_length"])
    plain_short = {(int(a), int(b)) for a, b in params("joint")["plain_short"]}
    xh = float(params("crossing")["half"])
    out_x = float(un["out_x"])
    p = Plan()
    frames = unit_frames()
    S_UNIT = "[paper: p.4 Sec. 3.1, seven 1x2 cells in three stages, tightly folded, Fig. 2(b)] [measured: Fig. 2(b)]"
    S_MZI = ("[paper: p.4 Sec. 3.1, symmetric MZI with two thermo-optic phase shifters and two adiabatic 50/50 "
             "splitters, Fig. 2(c)] [measured: Fig. 2(b)-(c)]")
    S_HEAT = ("[paper: p.4, 224 TiN heaters of about 1 kOhm, about 50 um between heaters of neighbouring cells] "
              "[measured: Fig. 2(c) pink bar and contact dots]")

    # ---- units ------------------------------------------------------------------------------------------------
    for blk, fr in frames.items():
        side = "input" if blk.startswith("in") else "output"
        idx = int(blk[-1])
        lbl = f"I{idx}" if side == "input" else f"O{idx}"
        for j, ym in MZI_Y.items():
            o = to_abs(fr, np.array([[0.0, ym]]))[0]
            stage = {4: 1, 3: 2, 5: 2}.get(j, 3)
            if side == "output":
                stage = 4 - stage
            o = np.array([g(o[0]), g(o[1])])
            cell_sub = f"{blk}_cell{j}"  # schematic group: the cell with its two heaters
            p.misc.setdefault("cell_names", {})[cell_sub] = (f"{lbl} unit, switch cell {j} (stage {stage}) and its "
                                                            f"two heaters", f"Cell {j}")
            p.add(Dev(f"{blk}_m{j}", "mzi", blk, (float(o[0]), float(o[1])), fr[1],
                      f"{lbl} unit, switch cell {j} (stage {stage})", S_MZI, sub=cell_sub))
            for a, lower in ((1, False), (2, True)):
                p.add(Dev(f"{blk}_m{j}_h{a}", "heater", blk, (float(o[0]), float(o[1])), fr[1],
                          f"{lbl} unit, switch cell {j} (stage {stage}), {'lower' if lower else 'upper'}-arm heater",
                          S_HEAT, sub=cell_sub, variant=(lower,)))
        for sfx, a, b, sd, key in LOOPS:
            Pl, rr = loop_pts(a, b, sd, float(un[key]))
            A = to_abs(fr, Pl)
            h0 = (0.0 if sd == "e" else 180.0) + fr[1]
            h1 = (180.0 if sd == "e" else 0.0) + fr[1]
            ida, idb = (f"{blk}_{a[0]}", a[1]), (f"{blk}_{b[0]}", b[1])
            ca, cb = a[0][1], b[0][1]
            if side == "output":
                ida, idb = idb, ida
                ca, cb = cb, ca
            p.wires.append(Wire(f"{blk}_{sfx}", blk, A, h0, h1, rr, w_rib, 0.0, ida, idb,
                                f"{lbl} unit, loop from switch cell {ca} to switch cell {cb}", S_UNIT,
                                f"wg_{sfx}_{side}"))
        for n in range(1, N + 1):
            Pl, rr = sbend_pts(n)
            A = to_abs(fr, Pl)
            p.wires.append(Wire(f"{blk}_sb{n}", blk, A, fr[1], fr[1], rr, w_rib, 0.0, ("", ""), ("", ""),
                                f"{lbl} unit, S-bend to output {n}", S_UNIT, f"wg_sb{n}_{side}"))

    # ---- network ----------------------------------------------------------------------------------------------
    xs = crossings()
    f_j = g(f90(r_min))  # on the grid: the joint bend is snapped onto (xn, yr - f_j)
    x_row0 = frames["in1"][0][0] + out_x  # rib end of each row-start taper
    y_vert0 = frames["out1"][0][1] + out_x  # rib end of each vertical-end taper
    vx = {(u, k): vert_x(vert_index(u, k)) for u in range(1, N + 1) for k in range(1, N + 1)}
    ry = {(u, k): row_y(row_index(u, k)) for u in range(1, N + 1) for k in range(1, N + 1)}
    vhits: dict[tuple[int, int], list[tuple[int, int]]] = {q: [] for q in xs}
    for row, hits in xs.items():
        for q in hits:
            vhits[q].append(row)
    S_NET = "[paper: p.5 Sec. 3.2, planar crossings of shallow-etched 6 um ridges at 80 um pitch, Fig. 2(d)]"
    S_X = "[paper: p.5 Sec. 3.2 and Fig. 3(a), crossing of two shallow-etched 6 um ridges, about 0.015 dB]"
    S_T = "[paper: p.5 exponential ridge-rib transition before each joint, Fig. 3(c); p.6 four transitions on I1-O1]"
    S_J = "[paper: p.5 fully etched narrow rib waveguides at the joints, s-bends where space is tight, Fig. 2(e)-(f)]"
    kinds = {"plain": 0, "vloop": 0, "hloop": 0}
    for (u, k), hits in xs.items():
        pid = f"p{u}{k}"
        sub = f"net_{pid}"
        xn, yr = vx[(u, k)], ry[(u, k)]
        gq = 9 - k
        nrow = 9 - u  # output unit port
        xlast = max((vx[q] for q in hits), default=None)
        row_free = xn - ((xlast + xh) if xlast is not None else (x_row0 + t_start))
        below = [q for q in vhits[(u, k)]]
        ybelow = max((ry[q] for q in below), default=None)
        vert_free = yr - ((ybelow + xh) if ybelow is not None else (y_vert0 + t_start))
        back = float(params("joint")["loop_back"])
        if row_free >= t_plain + f_j - 1e-6 and vert_free >= t_plain + f_j - 1e-6:
            kind, tlb, tlc = "plain", t_plain, t_plain
            jsrc = "[measured: Fig. 2(e) bend joint]"
        elif (u, k) in plain_short and row_free >= t_plain + f_j - 1e-6 and vert_free >= t_short + f_j + 0.5:
            kind, tlb, tlc = "plain", t_plain, t_short
            jsrc = "[measured: Fig. 2(d) plain corner, no loop above the row; short vertical transition]"
        elif vert_free < t_plain + f_j and row_free >= t_loop + back:
            kind, tlb, tlc = "vloop", t_loop, t_loop_end
            jsrc = ("[measured: Fig. 2(f) loop shape] [estimate: Fig. 2(f) shows one such loop at an unstated place; "
                    "not resolved on Fig. 2(a), drawn where the vertical has one free pitch below its joint]")
        elif row_free < t_plain + f_j:
            kind, tlb, tlc = "hloop", t_loop_end, t_loop
            jsrc = ("[measured: Fig. 2(d) loops past the vertical on the I8 rows at 2d (322, 455), (495, 435), (670, 413) "
                    "px; Fig. 2(f) loop shape, mirrored]")
        else:
            raise ValueError(f"{pid}: no joint fits (row free {row_free:.1f}, vertical free {vert_free:.1f})")
        kinds[kind] += 1
        # joint geometry
        if kind == "plain":
            pen = Pen(xn - f_j, yr, 0.0).euler(-90, r_min)
            Jp = snap(pen.array(), (xn, yr - f_j))
            jr, tb_x, tc_y = pen.rmin, xn - f_j, yr - f_j
        else:
            Vp, jr, yend = vloop_pts(xn, yr)
            if kind == "vloop":
                Jp, tb_x, tc_y = Vp, xn - back, yr + yend
            else:  # mirror across the joint's diagonal, direction reversed
                Jp = np.column_stack([xn + (Vp[::-1, 1] - yr), yr + (Vp[::-1, 0] - xn)])
                tb_x, tc_y = xn + yend, yr - back
        # devices: tapers (origin at the rib end)
        ta, tb, tc, td = f"{pid}_ta", f"{pid}_tb", f"{pid}_tc", f"{pid}_td"
        S_TS = S_T + " [measured: Fig. 2(b), 2(d) short transition at the unit]"
        p.add(Dev(ta, "taper", "network", (x_row0, yr), 0.0, f"I{u}-O{k} row, ridge transition at the unit output",
                  S_TS, sub, (t_start,)))
        p.add(Dev(tb, "taper", "network", (tb_x, yr), 180.0, f"I{u}-O{k} row, ridge-rib transition before the joint",
                  S_T, sub, (tlb,)))
        p.add(Dev(tc, "taper", "network", (xn, tc_y), -90.0, f"I{u}-O{k} vertical, rib-ridge transition after the joint",
                  S_T, sub, (tlc,)))
        p.add(Dev(td, "taper", "network", (xn, y_vert0), 90.0, f"I{u}-O{k} vertical, ridge transition at the output unit",
                  S_TS, sub, (t_start,)))
        # crossings on this row
        for q in hits:
            p.add(Dev(f"x{u}{k}_{q[0]}{q[1]}", "crossing", "network", (vx[q], yr), 0.0,
                      f"Crossing of the I{u}-O{k} row and the I{q[0]}-O{q[1]} vertical", S_X, sub))
        # row segments: ta.o2 -> crossings -> tb.o2
        stops = [((ta, "o2"), x_row0 + t_start)]
        for q in hits:
            stops.append(((f"x{u}{k}_{q[0]}{q[1]}", "o1"), vx[q] - xh))
            stops.append(((f"x{u}{k}_{q[0]}{q[1]}", "o3"), vx[q] + xh))
        stops.append(((tb, "o2"), tb_x - tlb))
        for i in range(0, len(stops), 2):
            (a_id, x0), (b_id, x1) = stops[i], stops[i + 1]
            L = x1 - x0
            if L < 0.5:
                raise ValueError(f"{pid}: row segment {i // 2} too short ({L:.2f} um)")
            p.wires.append(Wire(f"{pid}_r{i // 2}", "network", np.array([[x0, yr], [x1, yr]]), 0.0, 0.0, math.inf,
                                w_ridge, slab, a_id, b_id, f"I{u}-O{k} row, ridge segment {i // 2}", S_NET,
                                f"wg_ridge_h_{L:.3f}", sub))
        # joint
        p.wires.append(Wire(f"{pid}_j", "network", Jp, 0.0, -90.0, jr, w_rib, 0.0, (tb, "o1"), (tc, "o1"),
                            f"I{u}-O{k} joint ({ {'plain': 'bend', 'vloop': 'loop above the row', 'hloop': 'loop past the vertical'}[kind] })",
                            S_J + " " + jsrc, f"wg_joint_{kind}", sub))
        # vertical segments: tc.o2 -> crossings (north port o2, south port o4) -> td.o2
        below_sorted = sorted(below, key=lambda q: -ry[q])
        stops = [((tc, "o2"), tc_y - tlc)]
        for q in below_sorted:
            xid = f"x{q[0]}{q[1]}_{u}{k}"
            stops.append(((xid, "o2"), ry[q] + xh))
            stops.append(((xid, "o4"), ry[q] - xh))
        stops.append(((td, "o2"), y_vert0 + t_start))
        for i in range(0, len(stops), 2):
            (a_id, y0), (b_id, y1) = stops[i], stops[i + 1]
            L = y0 - y1
            if L < 0.5:
                raise ValueError(f"{pid}: vertical segment {i // 2} too short ({L:.2f} um)")
            p.wires.append(Wire(f"{pid}_v{i // 2}", "network", np.array([[xn, y0], [xn, y1]]), -90.0, -90.0, math.inf,
                                w_ridge, slab, a_id, b_id, f"I{u}-O{k} vertical, ridge segment {i // 2}", S_NET,
                                f"wg_ridge_v_{L:.3f}", sub))
        p.paths[(u, k)] = {"row": row_index(u, k), "vert": vert_index(u, k), "joint": kind, "row_x": len(hits),
                           "vert_x": len(below), "x": xn, "y": yr, "g": gq, "port": nrow}
    p.misc["joints"] = kinds

    # unit S-bends: connect to the network tapers
    for w in p.wires:
        if "_sb" not in w.id:
            continue
        blk, n = w.id.split("_sb")
        n = int(n)
        cell, port = OUT_PORT[n]
        if blk.startswith("in"):
            u, k = int(blk[2:]), n
            w.a, w.b = (f"{blk}_{cell}", port), (f"p{u}{k}_ta", "o1")
        else:
            k, u = int(blk[3:]), 9 - n
            w.a, w.b = (f"p{u}{k}_td", "o1"), (f"{blk}_{cell}", port)

    # ---- inputs and outputs -------------------------------------------------------------------------------------
    cp = params("coupler")
    L_c = float(cp["length"])
    S_EC = ("[paper: p.6 cleaved-fiber coupling with a silicon inverse taper and a 6 um x 6 um SiO2 cantilever, "
            "about 3.5 dB per facet] [measured: Fig. 2(a) coupler stubs and cantilever bars]")
    S_FAN = "[measured: Fig. 2(a) input bundle at x 105-125 px] [assumed: lane order without crossings, 25 um bends]"
    lanes_in = [float(v) for v in pl["input"]["lane_x"]]
    f_r = f90(r_route)
    for u in range(1, N + 1):
        yc = Y(pl["input"]["coupler_y0"] + pl["input"]["coupler_pitch"] * (u - 1))
        p.add(Dev(f"ci{u}", "coupler", "inputs", (0.0, yc), 0.0, f"Input coupler I{u}", S_EC))
        tgt = to_abs(frames[f"in{u}"], port_local("m4", "o2")[None, :])[0]
        lane = lanes_in[u - 1] if u <= 4 else lanes_in[8 - u]
        up = tgt[1] > yc
        pen = Pen(L_c, yc, 0.0)
        pen.straight(lane - f_r - L_c).euler(90 if up else -90, r_route)
        pen.straight(abs(tgt[1] - yc) - 2 * f_r).euler(-90 if up else 90, r_route)
        pen.straight(tgt[0] - (lane + f_r))
        p.wires.append(Wire(f"ri{u}", "inputs", snap(pen.array(), tgt), 0.0, 0.0, pen.rmin, w_rib, 0.0,
                            (f"ci{u}", "o1"), (f"in{u}_m4", "o2"), f"Input route I{u}", S_FAN, f"wg_ri{u}"))
    lanes_out = [float(v) for v in pl["output"]["lane_y"]]
    S_FO = ("[measured: Fig. 2(a) output units 1-4 route east and 5-8 west to the couplers] [assumed: lanes below the "
            "loops, 25 um bends]")
    for k in range(1, N + 1):
        gq = 9 - k
        xc = X(pl["output"]["coupler_x0"] + pl["output"]["coupler_pitch"] * (gq - 1))
        p.add(Dev(f"co{k}", "coupler", "outputs", (xc, 0.0), 90.0, f"Output coupler O{k}", S_EC))
        st = to_abs(frames[f"out{k}"], port_local("m4", "o2")[None, :])[0]
        lane = lanes_out[min(abs(gq - 4), abs(gq - 5))]
        east = xc > st[0]
        pen = Pen(st[0], st[1], -90.0)
        pen.straight(st[1] - (lane + f_r)).euler(90 if east else -90, r_route)
        pen.straight(abs(xc - st[0]) - 2 * f_r).euler(-90 if east else 90, r_route)
        pen.straight(lane - f_r - L_c)
        p.wires.append(Wire(f"ro{k}", "outputs", snap(pen.array(), (xc, L_c)), -90.0, -90.0, pen.rmin, w_rib, 0.0,
                            (f"out{k}_m4", "o2"), (f"co{k}", "o1"), f"Output route O{k}", S_FO, f"wg_ro{k}"))

    # every device origin and every waveguide end on the 1 nm grid (seams between cells close exactly)
    def off(v: float) -> bool:
        return abs(v / GRID - round(v / GRID)) > 1e-6

    bad = [d.id for d in p.devs.values() if off(d.xy[0]) or off(d.xy[1])]
    bad += [w.id for w in p.wires if any(off(float(v)) for v in (*w.pts[0], *w.pts[-1]))]
    if bad:
        raise ValueError(f"plan coordinates off the 1 nm grid: {bad[:8]} ({len(bad)})")

    # ---- metal --------------------------------------------------------------------------------------------------
    ww = float(me["wire_width"])  # bundle wires (buses, wedges, west bar, south group)
    lw = float(me["lead_width"])  # heater leads outside the bundles
    pw_ = float(me["pad_lead_width"])  # pad leads
    bp = float(me["bus_pitch"])
    cx, cy, mt = float(hz["contact_x"]), float(hz["contact_y"]), float(hz["m2_tab"])
    S_W = ("[paper: p.4 224 heaters on two shared ground pads] [measured: Fig. 2(a) leads, bus fan-outs and pad rows "
           "on 3-6x crops; Fig. 2(c) lead width; Fig. 2(a) pad-lead width and bus pitch] [assumed: one lane per wire, "
           "pads in bus order, 2 um bundle wires]")
    S_P = "[measured: Fig. 2(a) pad rows, 56 pads per row, two rows per side]"
    hname = {d.id: d.name for d in p.devs.values() if d.kind == "heater"}

    # heater contact positions (absolute) from the device frames
    def contacts(blk: str) -> list[tuple[str, np.ndarray, np.ndarray]]:
        fr = frames[blk]
        out = []
        for j, ym in MZI_Y.items():
            for a, s in ((1, 1.0), (2, -1.0)):
                e1 = to_abs(fr, np.array([[-cx, ym + s * cy]]))[0]
                e2 = to_abs(fr, np.array([[cx, ym + s * cy]]))[0]
                out.append((f"{blk}_m{j}_h{a}", np.array([g(v) for v in e1]), np.array([g(v) for v in e2])))
        return out

    def signal(mid: str, blk: str, hid: str, lead: list, bundle: list, padlead: list, name: str) -> None:
        """One signal line: heater lead (lw), bundle wire (ww), pad lead (pw_); labels at both ends."""
        lines = [np.array(lead, float), np.array(bundle, float), np.array(padlead, float)]
        p.metal.append(Metal(mid, blk, lines, [lw, ww, pw_], hid,
                             [_along(lead, 2.0, False), _along(padlead, 6.0, True)], name, S_W))

    m = pl["metal"]
    # input side ---------------------------------------------------------------------------------------------------
    sig_in = sorted((c for u in range(1, N + 1) for c in contacts(f"in{u}")), key=lambda c: -c[2][1])
    xt = frames["in1"][0][0]
    lane0 = g(xt + cx + mt / 2 + float(me["lane_clear"]))
    wp = float(me["wedge_pitch"])
    y_bus0 = g(Y(m["top_bus_south_y"]) + ww / 2)
    y_bar0 = g(Y(m["west_bar_y"]) + ww / 2)
    tup = [float(v) for v in pads["top_upper"]]
    tlo = [float(v) for v in pads["top_lower"]]
    y_up = g((Y(m["top_upper_y"][1]) + Y(m["top_upper_y"][0])) / 2)
    y_lo = g((Y(m["top_lower_y"][1]) + Y(m["top_lower_y"][0])) / 2)
    y_bar_top = y_bar0 + bp * 13
    for t, (hid, _e1, e2) in enumerate(sig_in):
        i = t
        if i % 2 == 0:
            xp = X(m["top_upper_x0"] + m["top_pitch"] * (i // 2))
            pw, ph, pyc = tup[0], tup[1], y_up
        else:
            xp = X(m["top_lower_x0"] + m["top_pitch"] * (i // 2))
            pw, ph, pyc = tlo[0], tlo[1], y_lo
        pid = f"pt{i + 1:03d}"
        p.add(Dev(pid, "pad", "metal_in", (xp, pyc), 0.0, f"Top pad {i + 1}: {hname[hid]}", S_P,
                  variant=(pw, ph, "s")))
        lx = g(lane0 + wp * t)
        yb = pyc - ph / 2
        if t < 14:
            yy = g(y_bar0 + bp * t)
        elif xp >= lx:
            yy = g(y_bus0 + bp * (len(sig_in) - 1 - t))
        else:  # first bus wire: its pad lies just west of its lane; jog above the west bar
            yy = g((y_bar_top + (y_lo - tlo[1] / 2)) / 2)
        signal(f"s_{hid}", "metal_in", hid, [e2, (lx, e2[1])], [(lx, e2[1]), (lx, yy), (xp, yy)],
               [(xp, yy - ww / 2), (xp, yb + 2.0)], f"Signal line, top pad {i + 1} to the {hname[hid]}")
        p.econn.append({"from": f"{hid}.e2", "to": f"{pid}.e1", "net": f"metal_in/{hid}", "source": S_W})
    gx = g(xt - float(me["ground_dx"]))
    gw = float(me["ground_width"])
    gr = float(me["ground_route_width"])
    gp = [float(v) for v in m["gnd_in_pad"]]
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(gp)
    gpc = (g((x0 + x1) / 2), g((y0 + y1) / 2))
    p.add(Dev("gpad_in", "gpad", "metal_in", gpc, 0.0, "Ground pad of the input switch array (top left)",
              "[paper: p.4 two shared ground pads] [measured: Fig. 2(a) top-left pad x 77-120, y 46-123 px]",
              variant=(abs(x1 - x0), abs(y1 - y0), "s")))
    ylow = min(e1[1] for _, e1, _ in sig_in) - gw / 2
    yg = Y(m["gnd_in_route"][1])
    xg2 = X(m["gnd_in_route"][0])
    gl = [np.array([(gx, ylow), (gx, yg + gr / 2)]),  # along the units, 9.4 um
          np.array([(gx, yg), (xg2, yg), (xg2, min(y0, y1) + 2.0)])]  # route to the pad, 25 um
    leads = [np.array([e1, (gx, e1[1])]) for _, e1, _ in sig_in]
    p.metal.append(Metal("gnd_in", "metal_in", gl + leads, [gw, gr] + [lw] * len(leads), "gnd",
                         [_along(list(gl[0]), 20.0, False), _along(list(gl[1]), 20.0, True)],
                         "Ground bus of the input switch array with its 112 heater leads",
                         "[paper: p.4 all heaters on two shared ground pads] [measured: Fig. 2(b) ground bus 5 px wide "
                         "100.5 px west of the trench column; Fig. 2(a) route to the top-left pad, 11.2 px FWHM]"))
    for hid, _, _ in sig_in:
        p.econn.append({"from": f"{hid}.e1", "to": "gpad_in.e1", "net": "metal_in/gnd",
                        "source": "[paper: p.4 heaters on two shared ground pads] [measured: Fig. 2(b) ground bus]"})
    p.misc["lead_width"] = lw

    # output side --------------------------------------------------------------------------------------------------
    sig_out = sorted((c for k in range(1, N + 1) for c in contacts(f"out{k}")), key=lambda c: c[2][0])
    y_lane0 = g(Y(m["bottom_bus_north_y"]) - ww / 2)
    x_v0 = g(X(m["right_wedge_west_x"]) + ww / 2)
    rin = [float(v) for v in pads["right_inner"]]
    rout = [float(v) for v in pads["right_outer"]]
    xi = g((X(m["right_inner_x"][0]) + X(m["right_inner_x"][1])) / 2)
    xo = g((X(m["right_outer_x"][0]) + X(m["right_outer_x"][1])) / 2)
    nwire = len(sig_out)
    south = [t for t in range(nwire)
             if Y(m["right_inner_y0"] + m["right_pitch"] * (t // 2) if t % 2 == 0
                  else m["right_outer_y0"] + m["right_pitch"] * (t // 2)) < y_lane0 - bp * t]
    s0 = min(south) if south else nwire
    if south and south != list(range(s0, nwire)):
        raise ValueError("right pads: the wires fed from the south are not the last ones")
    # south group: lanes packed west of the inner pad column (the east-most lane 1.5 um clear of it plus a lane gap),
    # the ground line west of them; Fig. 2(a) band x 2411-2435 px at y 2160-2300 holds both
    xg_w = X(m["gnd_out_west_x"])
    x_s0 = g(xg_w + gw + (bp - ww) + ww / 2)
    if x_s0 + bp * (nwire - 1 - s0) + ww / 2 + 1.5 > X(m["right_inner_x"][0]):
        raise ValueError("south group: lanes reach the inner pad column")
    for t, (hid, _e1, e2) in enumerate(sig_out):
        if t % 2 == 0:
            ypc = Y(m["right_inner_y0"] + m["right_pitch"] * (t // 2))
            pw, ph, pxc = rin[0], rin[1], xi
        else:
            ypc = Y(m["right_outer_y0"] + m["right_pitch"] * (t // 2))
            pw, ph, pxc = rout[0], rout[1], xo
        pid = f"pr{t + 1:03d}"
        p.add(Dev(pid, "pad", "metal_out", (pxc, ypc), 0.0, f"Right pad {t + 1}: {hname[hid]}", S_P,
                  variant=(pw, ph, "w")))
        yl = g(y_lane0 - bp * t)
        xv = g(x_v0 + bp * t if t < s0 else x_s0 + bp * (nwire - 1 - t))
        # the top-most right pad reaches above the top bus's south edge: its lead enters the pad's lower part, between
        # the bus (6 um clear) and the next lead (2 um clear), at the pad-lead width where that band allows it
        yf, plw = ypc, pw_
        top = Y(m["top_bus_south_y"]) - 6.0
        if ypc + pw_ / 2 > top:
            nxt = Y(m["right_outer_y0"] + m["right_pitch"] * ((t + 1) // 2)) if t % 2 == 0 else \
                Y(m["right_inner_y0"] + m["right_pitch"] * ((t + 1) // 2))
            lo = nxt + pw_ / 2 + 2.0
            plw = min(pw_, top - lo)
            yf = g((top + lo) / 2)
            if plw < 10.0 or yf - plw / 2 < ypc - ph / 2 - plw:
                raise ValueError(f"right pad {t + 1}: no room for its lead")
        signal(f"s_{hid}", "metal_out", hid, [e2, (e2[0], yl)], [(e2[0], yl), (xv, yl), (xv, yf)],
               [(xv - ww / 2, yf), (pxc - pw / 2 + 2.0, yf)], f"Signal line, right pad {t + 1} to the {hname[hid]}")
        if plw != pw_:
            p.metal[-1].widths[-1] = round(plw, 3)
        p.econn.append({"from": f"{hid}.e2", "to": f"{pid}.e1", "net": f"metal_out/{hid}", "source": S_W})
    p.misc["south_group"] = nwire - s0
    gp = [float(v) for v in m["gnd_out_pad"]]
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(gp)
    gpc = (g((x0 + x1) / 2), g((y0 + y1) / 2))
    p.add(Dev("gpad_out", "gpad", "metal_out", gpc, 0.0, "Ground pad of the output switch array (bottom right)",
              "[paper: p.4 two shared ground pads] [measured: Fig. 2(a) bottom-right pad x 2435-2522, y 2502-2545 px]",
              variant=(abs(x1 - x0), abs(y1 - y0), "w")))
    yt = frames["out1"][0][1]
    ygb = g(yt - float(me["ground_dx"]))
    xmin = min(e1[0] for _, e1, _ in sig_out) - gw / 2
    xgv = g(xg_w + gw / 2)  # the ground line beside the south group
    xgr = g(xg_w + gr / 2)  # the wide part below the last south lane
    ygs = Y(m["gnd_out_y"])
    y_last = min(Y(m["right_inner_y0"] + m["right_pitch"] * (t // 2)) if t % 2 == 0
                 else Y(m["right_outer_y0"] + m["right_pitch"] * (t // 2)) for t in range(s0, nwire)) if s0 < nwire else ygb
    y_wide = g(y_last - pw_ / 2 - 6.0)  # 6 um below the last south pad lead
    gl = [np.array([(xmin, ygb), (xgv, ygb), (xgv, y_wide)]),  # along the units and beside the south group, 9.4 um
          np.array([(xgr, y_wide + gr / 2 - gw), (xgr, ygs), (min(x0, x1) + 2.0, ygs)])]  # route to the pad, 25 um
    if y_wide + gr / 2 - gw < ygs + gr / 2:
        raise ValueError("output ground: the wide part does not fit above the pad arm")
    leads = [np.array([e1, (e1[0], ygb)]) for _, e1, _ in sig_out]
    p.metal.append(Metal("gnd_out", "metal_out", gl + leads, [gw, gr] + [lw] * len(leads), "gnd",
                         [_along(list(gl[0]), 20.0, False), _along(list(gl[1]), 20.0, True)],
                         "Ground bus of the output switch array with its 112 heater leads",
                         "[paper: p.4 all heaters on two shared ground pads] [measured: Fig. 2(a) ground bus at y 2264 "
                         "px south of the trench row, band west edge x 2410-2412 px, 11.8 px FWHM where it runs alone, "
                         "arm into the bottom-right pad at y 2521.5 px]"))
    for hid, _, _ in sig_out:
        p.econn.append({"from": f"{hid}.e1", "to": "gpad_out.e1", "net": "metal_out/gnd",
                        "source": "[paper: p.4 heaters on two shared ground pads] [measured: Fig. 2(a) ground bus]"})
    return p

def _along(pts: list, d: float, from_end: bool) -> tuple[float, float]:
    q = [np.asarray(v, float) for v in (pts[::-1] if from_end else pts)]
    u = (q[1] - q[0]) / np.hypot(*(q[1] - q[0]))
    r = q[0] + u * min(d, 0.5 * float(np.hypot(*(q[1] - q[0]))))
    return float(r[0]), float(r[1])
