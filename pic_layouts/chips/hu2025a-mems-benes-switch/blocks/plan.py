"""Placement plan of the 64 x 64 Benes switch array: every device and waveguide piece in GDS um (shared by build.py
and netlist_gen.py, so the netlist and the layout come from one geometry).

Topology (validated against the paper: 352 cells, 1824 crossings, and every per-path crossing count of Supplementary
Table 2, p.45-46). Eleven stages of 32 switch cells; ten connection shuffles. With tracks numbered 0..63 from the
top, shuffle s = 1..5 is the block unshuffle of size B = 64 / 2^(s - 1) (track 2 j + b -> b B / 2 + j inside each
block of B tracks) and shuffle s = 6..10 the mirrored block shuffle with B = 4, 8, 16, 32, 64. In the all-OFF (bar)
state input i reaches output i (paper p.45).

Each shuffle is drawn as a triangular lattice of 45 deg crossings (Fig. 4a / 4c / S16b): an odd-even transposition
network with B / 2 - 1 crossing layers, layer t joining track pairs (k, k + 1) with k = t mod 2 that still need to
swap (B / 2 - t crossings per block at layer t of an unshuffle; the shuffles use the same swaps in reverse layer
order). Every line crosses on consecutive layers, one track per crossing, always in the same direction.

Geometry (config/cells.yaml `lattice`): layer t of shuffle s at x = X_s + a + (t - 1) D; crossing centres half a
track pitch between two tracks. Waveguide pieces: entry (track straight, Euler 45 deg, 45 deg straight to the
crossing arm), segment (crossing to crossing: 45 deg straight, Euler 45 deg to the across-track direction, straight,
Euler 45 deg back, 45 deg straight), exit (mirror of the entry) and straight through-lines for lines that do not
cross. Fans: grating coupler -> straight -> one S-bend (p = 0.5, Rmin 20 um) at the measured jog x -> straight -> stage
1 port (and mirrored at the output).
"""

from __future__ import annotations

import functools
import math
from dataclasses import dataclass, field

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg

from ..cells import euler
from ..cells.common import layer, params
from ..cells.wg import Pen, arc_length, snap, wide_profile

N = 64
STAGES = 11
SHUFFLE_B = [64, 32, 16, 8, 4, 4, 8, 16, 32, 64]
SHUFFLE_KIND = ["u"] * 5 + ["s"] * 5


@dataclass
class Dev:
    id: str
    kind: str  # switch | crossing | gc
    block: str  # GDS block (top-level) cell
    xy: tuple[float, float]  # instance origin, um
    rot: float  # deg
    name: str
    src: str
    sub: str | None = None  # netlist-only sub-block
    bbox: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)  # um
    variant: str = ""  # cell variant (switch: probe ground landing side)


@dataclass
class Wire:
    id: str
    block: str
    cell: str  # route cell name (shared cells for identical geometry)
    origin: tuple[float, float]  # instance origin = start point, um
    pts: np.ndarray  # local centre line (start at 0, 0)
    h0: float
    h1: float
    rmin: float
    a: tuple[str, str]  # (device id, port) at the start
    b: tuple[str, str]  # (device id, port) at the end
    name: str
    src: str
    sub: str | None = None
    profile: tuple[tuple[float, float], ...] = ()  # width knots (arc length, width); () = constant wg_width
    width: float | None = None  # constant width when not wg_width

    @property
    def abs_pts(self) -> np.ndarray:
        return self.pts + np.asarray(self.origin)


@dataclass
class Plan:
    devs: dict[str, Dev] = field(default_factory=dict)
    wires: list[Wire] = field(default_factory=list)
    stage_x: list[float] = field(default_factory=list)
    track_y: list[float] = field(default_factory=list)
    gc_y: list[float] = field(default_factory=list)
    layers: dict[int, list[float]] = field(default_factory=dict)  # shuffle -> layer x list
    cross_count: dict[int, list[int]] = field(
        default_factory=dict
    )  # shuffle -> crossings of the line entering at track g

    def crossings_per_path(self) -> list[int]:
        """Crossings met by input i (all-OFF, bar: input i -> output i) summed over the ten shuffles."""
        out = []
        for i in range(N):
            g, n = i, 0
            for si in range(10):
                n += self.cross_count[si + 1][g]
                g = shuffle_map(SHUFFLE_B[si], SHUFFLE_KIND[si], g)
            if g != i:
                raise AssertionError(f"path {i + 1} ends at output {g + 1}")
            out.append(n)
        return out


def g3(v: float) -> float:
    return round(float(v), 3)


def swaps_unshuffle(B: int) -> list[list[int]]:
    """Per layer (1..B/2-1), the local upper-track indices k of the swaps (k, k + 1) of the block unshuffle."""
    tgt = {2 * j + b: b * B // 2 + j for j in range(B // 2) for b in (0, 1)}
    pos = list(range(B))
    out = []
    for t in range(1, B // 2):
        lay = []
        for k in range(t % 2, B - 1, 2):
            if tgt[pos[k]] > tgt[pos[k + 1]]:
                pos[k], pos[k + 1] = pos[k + 1], pos[k]
                lay.append(k)
        out.append(lay)
    if any(tgt[pos[k]] != k for k in range(B)):
        raise AssertionError(f"odd-even network does not realise the B = {B} unshuffle")
    return out


def shuffle_map(B: int, kind: str, p: int) -> int:
    blk, q = divmod(p, B)
    if kind == "u":
        j, b = divmod(q, 2)
        return blk * B + b * (B // 2) + j
    b, j = divmod(q, B // 2)
    return blk * B + 2 * j + b


@functools.cache
def _bend(radius: float, angle: float, p: float, step: float) -> tuple[float, float]:
    e = euler.points(radius, angle, p, step)[-1]
    return float(e[0]), float(e[1])


def _theta_for_rise(rise: float, R: float, p: float) -> float:
    """Turn angle (rad) of each half of an S-bend of minimum radius R whose lateral offset is `rise`."""
    lo, hi = 1e-9, math.pi / 2
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if 2 * R * euler._unit_end(mid, p)[1] < rise:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def plan() -> Plan:
    cfg = chipcfg.active()
    s = cfg.um_per_px()
    H = cfg.image_size()[1]
    pl = cfg.load("placement.yaml")
    lat = params("lattice")
    sc = params("switch_cell")
    step = float(params("xsection")["step_deg"])
    R, pE = float(lat["bend_radius"]), float(lat["euler_p"])
    D, A, P = float(lat["layer_pitch"]), float(lat["stage_to_first_layer"]), float(lat["track_pitch"])
    xc = params("crossing")
    d = round(float(xc["arm_length"]) * math.cos(math.pi / 4), 3)  # crossing port offset (cells/crossing.py)
    from ..cells.switch import switch_cell_swx

    port_x, y_up = float(switch_cell_swx().ports["o4"].center[0]), float(sc["port_y_upper"])

    out = Plan()
    ymid = g3((H - 0.5 * (float(pl["tracks"]["y_mid"]) + float(pl["tracks"]["couplers_y_mid"]))) * s)
    out.track_y = [g3(ymid + (31.5 - k) * P) for k in range(N)]
    pitch_fa = float(params("gc")["array_pitch"])
    out.gc_y = [g3(ymid + (31.5 - k) * pitch_fa) for k in range(N)]
    # stage x: centre from the picture, gaps from the lattice (2 a + (n - 1) D)
    xcen = g3(float(pl["stages"]["centre_x"]) * s)
    n_lay = [b // 2 - 1 for b in SHUFFLE_B]
    gaps = [2 * A + (n - 1) * D for n in n_lay]
    X = [0.0] * STAGES
    X[5] = xcen
    for k in range(4, -1, -1):
        X[k] = g3(X[k + 1] - gaps[k])
    for k in range(6, STAGES):
        X[k] = g3(X[k - 1] + gaps[k - 1])
    out.stage_x = X
    tol = float(pl["stages"]["stage_fit_tolerance_px"])
    for k, (xd, xm) in enumerate(zip(X, pl["stages"]["x"], strict=True)):
        if abs(xd / s - float(xm)) > tol:
            raise AssertionError(f"stage {k + 1}: placed at {xd / s:.2f} px, measured centroid {xm} px")
    xs = params("xsection")
    w_base, w_wide = float(xs["wg_width"]), float(xs["wide_width"])
    wide_min, wide_t = float(xs["wide_min_straight"]), float(xs["wide_taper_length"])

    # ---- switch cells
    for st in range(STAGES):
        for c in range(N // 2):
            did = f"sw{st + 1:02d}_{c + 1:02d}"
            oy = g3(out.track_y[2 * c] - y_up)
            out.devs[did] = Dev(
                did,
                "switch",
                f"stage{st + 1:02d}",
                (X[st], oy),
                0.0,
                f"Switch cell {st + 1}-{c + 1}",
                "[paper: p.12, 352 switch cells, Benes topology; p.25 Fig. 4a-b] [measured: stage column x "
                "and track rows on Fig. 4a]",
                variant="w" if st == STAGES - 1 else "e",
            )

    ex45, ey45 = _bend(R, 45.0, pE, step)
    c45 = math.cos(math.pi / 4)
    s_e = (P / 2 - d - ey45) / c45  # entry / exit 45 deg straight
    dx_seg, dy_seg = D - 2 * d, P - 2 * d
    e_seg = (dx_seg - 2 * ey45) / (2 * c45)
    f_seg = dy_seg - 2 * e_seg * c45 - 2 * ex45
    if min(s_e, e_seg, f_seg) < 0:
        raise ValueError(f"lattice does not fit: s_e {s_e:.3f} e {e_seg:.3f} f {f_seg:.3f}")
    src_lat = (
        "[paper: p.12 and p.42, connection shuffles of 1.2 um waveguides with Euler bends (Rmin 20 um) and "
        "varied-width MMI crossings; p.42, 1824 crossings; p.45-46 Table 2, straights longer than about 170 um "
        "at 3 um] [measured: layer pitch and stage gaps on Fig. 4a]"
    )

    def piece(kind: str, L: float = 0.0) -> tuple[str, np.ndarray, float, float]:
        """(cell name, local centre line, h0, h1) of one lattice piece; dn = towards higher track numbers (down)."""
        sgn = -1.0 if kind.endswith("dn") else 1.0
        if kind.startswith("seg"):
            pen = Pen(0, 0, 45 * sgn).straight(e_seg).euler(45 * sgn, R, pE, step).straight(f_seg)
            pen.euler(-45 * sgn, R, pE, step).straight(e_seg)
            end = (dx_seg, sgn * dy_seg)
            name = f"wg_seg_{kind[-2:]}"
            h0 = h1 = 45 * sgn
        elif kind.startswith("in"):
            pen = Pen(0, 0, 0).straight(L).euler(45 * sgn, R, pE, step).straight(s_e)
            end = (L + ex45 + s_e * c45, sgn * (P / 2 - d))
            name = f"wg_in_{kind[-2:]}_{L:.3f}".replace(".", "p")
            h0, h1 = 0.0, 45 * sgn
        elif kind.startswith("out"):
            pen = Pen(0, 0, 45 * sgn).straight(s_e).euler(-45 * sgn, R, pE, step).straight(L)
            end = (L + ex45 + s_e * c45, sgn * (P / 2 - d))
            name = f"wg_out_{kind[-2:]}_{L:.3f}".replace(".", "p")
            h0, h1 = 45 * sgn, 0.0
        else:
            pen = Pen(0, 0, 0).straight(L)
            end = (L, 0.0)
            name = f"wg_thru_{L:.3f}".replace(".", "p")
            h0 = h1 = 0.0
        return name, snap(pen.array(), (g3(end[0]), g3(end[1]))), h0, h1

    def prof(pts: np.ndarray) -> tuple[tuple[float, float], ...]:
        return tuple(wide_profile(pts, w_base, w_wide, wide_min, wide_t))

    xports = {"dn": ("o2", "o4"), "up": ("o1", "o3")}  # (enter, exit) crossing ports
    poff = {"o1": (-d, -d), "o2": (-d, d), "o3": (d, d), "o4": (d, -d)}
    for si in range(10):
        sh = si + 1
        B, kind = SHUFFLE_B[si], SHUFFLE_KIND[si]
        sw_u = swaps_unshuffle(B)
        sw = sw_u if kind == "u" else sw_u[::-1]
        nl = len(sw)
        xl = [g3(X[si] + A + t * D) for t in range(nl)]
        out.layers[sh] = xl
        blk = f"shuffle{sh:02d}"
        sub_of = (lambda t, blk=blk: f"{blk}_l{t + 1:02d}") if nl >= 3 else (lambda t: None)
        hist: dict[int, list[tuple[int, int, str]]] = {g: [] for g in range(N)}
        pos = list(range(N))  # pos[track] = line (its input track)
        for t, lay in enumerate(sw):
            for b0 in range(0, N, B):
                for k in lay:
                    kg = b0 + k
                    cid = f"x{sh:02d}_{t + 1:02d}_{kg + 1:02d}"
                    yc = g3(out.track_y[kg] - P / 2)
                    out.devs[cid] = Dev(
                        cid,
                        "crossing",
                        blk,
                        (xl[t], yc),
                        0.0,
                        f"Crossing, shuffle {sh}, layer {t + 1}, tracks {kg + 1}-{kg + 2}",
                        "[paper: p.42-43, varied-width MMI crossing; 1824 in total] [measured: lattice "
                        "layer and track rows on Fig. 4a]",
                        sub_of(t),
                    )
                    a, b = pos[kg], pos[kg + 1]
                    hist[a].append((t, kg, "dn"))
                    hist[b].append((t, kg, "up"))
                    pos[kg], pos[kg + 1] = b, a
        for g in range(N):
            gout = shuffle_map(B, kind, g)
            if pos[gout] != g:
                raise AssertionError(f"shuffle {sh}: line {g} ends at {pos.index(g)}, expected {gout}")
        left_port = lambda g, sh=sh: (f"sw{sh:02d}_{g // 2 + 1:02d}", "o3" if g % 2 == 0 else "o4")  # noqa: E731
        right_port = lambda g, sh=sh: (f"sw{sh + 1:02d}_{g // 2 + 1:02d}", "o2" if g % 2 == 0 else "o1")  # noqa: E731
        x0, x1 = g3(X[si] + port_x), g3(X[si + 1] - port_x)
        for g in range(N):
            h = hist[g]
            gout = shuffle_map(B, kind, g)
            out.cross_count.setdefault(sh, [0] * N)[g] = len(h)
            wid = lambda i, sh=sh, g=g: f"w{sh:02d}_{g + 1:02d}_{i}"  # noqa: E731
            nm = lambda i, sh=sh, g=g: f"Shuffle {sh} waveguide, track {g + 1}, piece {i + 1}"  # noqa: E731
            if not h:
                name, pts, h0, h1 = piece("thru", x1 - x0)
                out.wires.append(
                    Wire(
                        wid(0),
                        blk,
                        name,
                        (x0, out.track_y[g]),
                        pts,
                        h0,
                        h1,
                        math.inf,
                        left_port(g),
                        right_port(gout),
                        nm(0),
                        src_lat,
                        profile=prof(pts),
                    )
                )
                continue
            dirs = {dd for _, _, dd in h}
            ts = [t for t, _, _ in h]
            if len(dirs) != 1 or ts != list(range(ts[0], ts[0] + len(ts))):
                raise AssertionError(f"shuffle {sh} line {g}: crossings {h} not consecutive in one direction")
            dd = h[0][2]
            ent, ext = xports[dd]
            cids = [f"x{sh:02d}_{t + 1:02d}_{kg + 1:02d}" for t, kg, _ in h]
            # entry
            t0, k0, _ = h[0]
            cx, cy = out.devs[cids[0]].xy
            ex_ = cx + poff[ent][0]
            L = g3(ex_ - x0 - ex45 - s_e * c45)
            name, pts, h0, h1 = piece(f"in_{dd}", L)
            out.wires.append(
                Wire(
                    wid(0),
                    blk,
                    name,
                    (x0, out.track_y[g]),
                    pts,
                    h0,
                    h1,
                    R,
                    left_port(g),
                    (cids[0], ent),
                    nm(0),
                    src_lat,
                    sub_of(t0),
                    profile=prof(pts),
                )
            )
            for i in range(1, len(h)):
                px, py = out.devs[cids[i - 1]].xy
                name, pts, h0, h1 = piece(f"seg_{dd}")
                org = (g3(px + poff[ext][0]), g3(py + poff[ext][1]))
                out.wires.append(
                    Wire(
                        wid(i),
                        blk,
                        name,
                        org,
                        pts,
                        h0,
                        h1,
                        R,
                        (cids[i - 1], ext),
                        (cids[i], ent),
                        nm(i),
                        src_lat,
                        sub_of(h[i - 1][0]),
                    )
                )
            tl, kl, _ = h[-1]
            px, py = out.devs[cids[-1]].xy
            org = (g3(px + poff[ext][0]), g3(py + poff[ext][1]))
            L = g3(x1 - org[0] - ex45 - s_e * c45)
            name, pts, h0, h1 = piece(f"out_{dd}", L)
            end = org + pts[-1]
            if abs(end[1] - out.track_y[gout]) > 2e-3 or abs(end[0] - x1) > 2e-3:
                raise AssertionError(f"shuffle {sh} line {g}: exit ends at {end}, expected ({x1}, {out.track_y[gout]})")
            out.wires.append(
                Wire(
                    wid(len(h)),
                    blk,
                    name,
                    org,
                    pts,
                    h0,
                    h1,
                    R,
                    (cids[-1], ext),
                    right_port(gout),
                    nm(len(h)),
                    src_lat,
                    sub_of(tl),
                    profile=prof(pts),
                )
            )

    # ---- fans and grating couplers
    from ..cells.gc import grating_coupler_focusing

    gc_build = {
        q.name: (round(float(q.center[0]), 3), round(float(q.center[1]), 3)) for q in grating_coupler_focusing().ports
    }
    fa = pl["fans"]
    cp = pl["couplers"]
    pF = float(params("fans")["euler_p"])
    w_nar, nar_base, nar_t = (
        float(xs["narrow_width"]),
        float(xs["narrow_base_length"]),
        float(xs["narrow_taper_length"]),
    )
    ex90, ey90 = _bend(R, 90.0, pF, step)
    src_fan = (
        "[paper: p.12 grating couplers at the input / output ports; p.17 80 um fiber-array pitch] [measured: "
        "coupler rows, track rows and the jog x of every fan line on Fig. 4a]"
    )
    for side in ("in", "out"):
        for k in range(N):
            dk = abs(k - 31.5)
            if side == "in":
                xj = g3((float(fa["jog_left_c"]) - float(fa["jog_left_m"]) * dk) * s)
                xf = float(cp["x_left"]) * s  # fiber point
                org_gc = (g3(xf + gc_build["o2"][0]), out.gc_y[k])  # rotated 180 deg: o2 lands at origin - o2.x
                gp = (g3(org_gc[0] - gc_build["o1"][0]), out.gc_y[k])  # o1 after 180 deg rotation
                rot = 180.0
                start, endp = gp, (g3(X[0] - port_x), out.track_y[k])
            else:
                xj = g3((float(fa["jog_right_c"]) + float(fa["jog_right_m"]) * dk) * s)
                xf = float(cp["x_right"]) * s
                org_gc = (g3(xf - gc_build["o2"][0]), out.gc_y[k])
                gp = (g3(org_gc[0] + gc_build["o1"][0]), out.gc_y[k])
                rot = 0.0
                start, endp = (g3(X[-1] + port_x), out.track_y[k]), gp
            gid = f"gc{'i' if side == 'in' else 'o'}_{k + 1:02d}"
            out.devs[gid] = Dev(
                gid,
                "gc",
                f"io_{side}",
                org_gc,
                rot,
                f"{'Input' if side == 'in' else 'Output'} {k + 1} grating coupler",
                "[paper: p.12 grating couplers; p.17 66-channel fiber array, 80 um, 8 deg; p.48 Fig. "
                "S18b focusing gratings] [measured: coupler row and column on Fig. 4a]",
            )
            rise = endp[1] - start[1]
            sg = 1.0 if rise > 0 else -1.0
            pen = Pen(start[0], start[1], 0.0)
            if abs(rise) > 2 * ey90:
                run = 2 * ex90
                pen.straight(xj - run / 2 - start[0]).euler(90 * sg, R, pF, step)
                pen.straight(abs(rise) - 2 * ey90).euler(-90 * sg, R, pF, step)
            elif abs(rise) > 1e-6:
                th = _theta_for_rise(abs(rise), R, pF)
                run = 2 * R * euler._unit_end(th, pF)[0]
                pen.straight(xj - run / 2 - start[0])
                s_mid = float(arc_length(pen.array())[-1])
                pen.euler(math.degrees(th) * sg, R, pF, step)
                s_mid = 0.5 * (s_mid + float(arc_length(pen.array())[-1]))
                pen.euler(-math.degrees(th) * sg, R, pF, step)
            pen.straight(endp[0] - pen.xy[0])
            Q = snap(pen.array(), endp)
            knots: tuple[tuple[float, float], ...] = ()
            if 22 <= k <= 41:  # paths 23-42: one 600 nm section around the S-bend (Table 2 L1)
                # centred on the S-bend where the fan allows, else moved away from the stage port (the jog sits
                # next to the stage column); the S-bend centre stays inside the section, its tail may carry the taper
                Ln, Sq = nar_base + abs(rise), float(arc_length(Q)[-1])
                gap_end = 2.0  # [assumed] 1.2 um straight kept at the port end
                if side == "in":
                    c0 = min(s_mid, Sq - gap_end - nar_t - Ln / 2)
                else:
                    c0 = max(s_mid, gap_end + nar_t + Ln / 2)
                if c0 - Ln / 2 - nar_t < 0 or c0 + Ln / 2 + nar_t > Sq or abs(c0 - s_mid) > Ln / 2:
                    raise ValueError(f"fan {side} {k + 1}: the 600 nm section does not fit around the S-bend")
                knots = (
                    (c0 - Ln / 2 - nar_t, w_base),
                    (c0 - Ln / 2, w_nar),
                    (c0 + Ln / 2, w_nar),
                    (c0 + Ln / 2 + nar_t, w_base),
                )
            sw_id = f"sw{1 if side == 'in' else 11:02d}_{k // 2 + 1:02d}"
            swp = ("o2" if k % 2 == 0 else "o1") if side == "in" else ("o3" if k % 2 == 0 else "o4")
            a, b = ((gid, "o1"), (sw_id, swp)) if side == "in" else ((sw_id, swp), (gid, "o1"))
            fid = f"f{'i' if side == 'in' else 'o'}_{k + 1:02d}"
            org = (float(Q[0][0]), float(Q[0][1]))
            out.wires.append(
                Wire(
                    fid,
                    f"io_{side}",
                    f"wg_fan_{side}_{k + 1:02d}",
                    org,
                    Q - np.asarray(org),
                    0.0,
                    0.0,
                    R if abs(rise) > 1e-6 else math.inf,
                    a,
                    b,
                    f"{'Input' if side == 'in' else 'Output'} {k + 1} fan waveguide",
                    src_fan
                    + (" [estimate: p.45-46 Table 2 L1, a 600 nm section of 160 um plus the rise]" if knots else ""),
                    profile=knots,
                )
            )

    # ---- alignment loops: outer couplers at channels 0 and 65, hairpins, vertical run outboard of the gratings
    lp = params("loop")
    pll = pl["loop"]
    wl, Rl, tl = float(lp["width"]), float(lp["bend_radius"]), float(lp["taper_length"])
    gap_l = float(lp["grating_gap"])
    gcc = grating_coupler_focusing()
    gb = kdb.Region(gcc.begin_shapes_rec(gcc.kcl.layer(*layer("WG")))).bbox().to_dtype(gcc.kcl.dbu)  # core only
    y0c, y65 = g3(ymid + 32.5 * pitch_fa), g3(ymid - 32.5 * pitch_fa)
    src_loop = (
        "[paper: p.17 66-channel fiber array; p.48 Fig. S18b loop guide outboard of the gratings] [measured: "
        "loop line, hairpins and outer channels on Fig. 4a] [estimate: width and grating gap from Fig. S18b]"
    )
    for side in ("in", "out"):
        sx = 1.0 if side == "in" else -1.0  # +1: inboard is +x
        xf = float(cp["x_left" if side == "in" else "x_right"]) * s
        org = lambda y, xf=xf, sx=sx: (g3(xf + sx * gc_build["o2"][0]), y)  # noqa: E731
        outer_end = org(0.0)[0] - sx * gb.right  # far end of the grating (rotated 180 deg on the input side)
        x_meas = float(pll["x_left" if side == "in" else "x_right"]) * s
        x_loop = g3(min(x_meas, outer_end - gap_l) if side == "in" else max(x_meas, outer_end + gap_l))
        x_hair = float(pll["hairpin_x_inner"][0 if side == "in" else 1]) * s - sx * wl / 2  # farthest centre line
        x_c = x_hair - sx * Rl
        ids = {}
        for pos, y in (("top", y0c), ("bottom", y65)):
            gid = f"gc{side[0]}_{pos}"
            out.devs[gid] = Dev(
                gid,
                "gc",
                f"io_{side}",
                org(y),
                180.0 if side == "in" else 0.0,
                f"{'Input' if side == 'in' else 'Output'}-side alignment coupler, "
                f"{'channel 0 above port 1' if pos == 'top' else 'channel 65 below port 64'}",
                src_loop,
            )
            ids[pos] = (g3(org(y)[0] - sx * gc_build["o1"][0]), y)
        a, b = ids["top"], ids["bottom"]
        h0 = 0.0 if side == "in" else 180.0
        turn = sx  # in: CCW turns; out: CW
        pen = Pen(a[0], a[1], h0).straight(abs(x_c - a[0])).arc(180.0 * turn, Rl, step)
        pen.straight(abs(pen.xy[0] - (x_loop + sx * Rl))).arc(90.0 * turn, Rl, step)
        pen.straight(abs(pen.xy[1] - (y65 - 2 * Rl + Rl))).arc(90.0 * turn, Rl, step)
        pen.straight(abs(x_c - pen.xy[0])).arc(180.0 * turn, Rl, step)
        pen.straight(abs(b[0] - pen.xy[0]))
        Q = snap(pen.array(), b)
        S = float(arc_length(Q)[-1])
        knots = ((0.0, w_base), (tl, wl), (S - tl, wl), (S, w_base))
        o = (float(Q[0][0]), float(Q[0][1]))
        out.wires.append(
            Wire(
                f"loop_{side}",
                f"io_{side}",
                f"wg_loop_{side}",
                o,
                Q - np.asarray(o),
                h0,
                (h0 + 180.0) % 360,
                Rl,
                (f"gc{side[0]}_top", "o1"),
                (f"gc{side[0]}_bottom", "o1"),
                f"{'Input' if side == 'in' else 'Output'}-side alignment loop waveguide",
                src_loop,
                profile=knots,
            )
        )
    return out
