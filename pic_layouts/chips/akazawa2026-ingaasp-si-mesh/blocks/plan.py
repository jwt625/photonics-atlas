"""Placement plan of the InGaAsP / silicon programmable mesh: every module, guide, lead, pad and mark in GDS um (shared by
build.py and netlist_gen.py, so the netlist and the layout come from one geometry).

Circuit, left to right [paper: p.5, an input vector layer of four interferometers and a Clements mesh of 2 x 2
interferometers with internal (theta) and external (phi) phase shifters] [measured: Fig. 3(a), every guide followed]:
  edge        14 edge couplers on a 127 um pitch; rows counted 0-15 from the top, 5 and 10 empty
  filters     two filter couplers on each guide but the outermost one, which is a plain loop from row 0 to row 15
  column 1    four input interferometers on rows 6-9; the free input and one output of each end blind, the other output is
              mode 1-4 of the mesh
  columns 2-9 phase shifters on the modes and a coupler behind them: 2, 3, 6, 7 on modes (1, 2) and (3, 4); 4, 5, 8, 9 on
              modes (2, 3) and, with an extra outer guide, on modes 1 and 4. Columns 2 + 3, 4 + 5, 6 + 7, 8 + 9 (external +
              internal) make one interferometer each
  outputs     the outer guides of column 5 and the six guides of column 9 run around the top or bottom of the mesh to rows
              1-4 and 11-14
"""

from __future__ import annotations

import functools
import math
from dataclasses import dataclass, field

import numpy as np

from pic_layouts.harness import chipcfg

from ..cells import devices as dv
from ..cells import euler
from ..cells.common import params


@dataclass
class Module:
    id: str  # c<column>_m<number from the top>
    col: int
    kind: str  # mzi_in | mzi_pair | mzi_side
    xy: tuple[float, float]
    flip: bool  # mzi_side: mirrored (lower half)


@dataclass
class Wire:
    id: str
    pts: np.ndarray
    h0: float
    h1: float
    rmin: float
    a: tuple[str, str]  # netlist end (instance, port)
    b: tuple[str, str]
    name: str
    src: str


@dataclass
class Lead:
    id: str
    pts: list[tuple[float, float]]
    pad: str
    to: tuple[str, str]  # (phase shifter, port)
    net: str
    col: int
    end_width: float | None


@dataclass
class Plan:
    modules: dict[str, Module] = field(default_factory=dict)
    wires: list[Wire] = field(default_factory=list)
    edges: dict[int, tuple[float, float]] = field(default_factory=dict)  # row -> xy
    filters: dict[str, tuple[float, float]] = field(default_factory=dict)
    leads: list[Lead] = field(default_factory=list)
    buses: dict[int, list[tuple[float, float]]] = field(default_factory=dict)
    pads: dict[str, tuple[float, float]] = field(default_factory=dict)
    pad_use: dict[str, str] = field(default_factory=dict)  # pad -> lead or bus id
    modes: dict[str, str] = field(default_factory=dict)
    cellargs: dict[str, dict] = field(default_factory=dict)
    misc: dict = field(default_factory=dict)


@functools.lru_cache(maxsize=1)
def raw() -> dict:
    return chipcfg.active().load("placement.yaml")


def g(v: float) -> float:
    """Snap to the 1 nm grid."""
    return round(float(v), 3)


def S() -> float:
    return chipcfg.active().um_per_px()


def X(px: float) -> float:
    return g(float(px) * S())


def Y(py: float) -> float:
    return g((chipcfg.active().image_size()[1] - float(py)) * S())


S_GUIDE = "[measured: Fig. 3(a) p.4, guide followed from end to end]"
KINDS = {2: "pp", 3: "pp", 4: "sps", 5: "ppp", 6: "pp", 7: "pp", 8: "sps", 9: "ppp"}
ROWNAME = {
    "in1": "input 1",
    "in2": "input 2",
    "in3": "input 3",
    "in4": "input 4",
    "out1": "output 1",
    "out2": "output 2",
    "out3": "output 3",
    "out4": "output 4",
    "out1b": "free port beside output 1",
    "out4b": "free port beside output 4",
    "mon1": "free port of column 5, mode 1 side",
    "mon4": "free port of column 5, mode 4 side",
    "loopback": "alignment loop",
}


def plan() -> Plan:
    p, pl = Plan(), raw()
    s = S()
    ro, co = pl["rows"], pl["columns"]
    pitch = 2 * g(float(ro["pitch"]) * s / 2)
    arm, arm_in = g(pitch / 2), g(float(ro["input_arm"]) * s / 2)
    y0 = Y(ro["mesh_mid"])
    lw = float(params("lead")["width"])
    half = float(params("ps")["length"]) / 2
    xb = -float(co["electrode_left"]) * s - half  # right edge of the common line from the block centre
    tab = g(xb - lw)
    x_dc = g(xb + float(co["coupler"]) * s)
    cx = {1: g(X(co["bus_right_1"]) - g(xb))}
    for c in range(2, 10):
        cx[c] = g(X(float(co["bus_right_2"]) + (c - 2) * float(co["pitch"])) - g(xb))
    xi, xo = g(X(co["coupler_in_1"]) - cx[1]), g(X(co["coupler_out_1"]) - cx[1])
    p.cellargs = {
        "mzi_in": {"arm": arm_in, "x_in": xi, "x_out": xo, "tab_end": tab},
        "mzi_pair": {"arm": arm, "x_dc": x_dc, "tab_end": tab},
        "mzi_side": {"arm": arm, "x_dc": x_dc, "tab_end": tab},
    }
    mode_y = {m: g(y0 + (2.5 - m) * pitch) for m in range(0, 6)}  # 0 and 5: the two outer guides
    row_y = {k: g(mode_y[1] + 2 * arm_in + (6 - k) * pitch) for k in range(16)}

    # ---- modules
    for i in range(4):
        p.modules[f"c1_m{i + 1}"] = Module(f"c1_m{i + 1}", 1, "mzi_in", (cx[1], g(mode_y[i + 1] + arm_in)), False)
    for c, kinds in KINDS.items():
        if kinds == "pp":
            ys = [g(y0 + pitch), g(y0 - pitch)]
        elif kinds == "ppp":
            ys = [g(y0 + 2 * pitch), y0, g(y0 - 2 * pitch)]
        else:
            ys = [mode_y[1], y0, mode_y[4]]
        for i, (k, y) in enumerate(zip(kinds, ys, strict=True)):
            u = f"c{c}_m{i + 1}"
            p.modules[u] = Module(u, c, "mzi_pair" if k == "p" else "mzi_side", (cx[c], y), k == "s" and i == 2)

    # ---- optical ends of the modules, by mode (0-5) and column
    d, ph = dv.dc_half(), dv.ps_half()

    def west(c: int, m: int) -> tuple[str, str]:
        """Phase shifter of column c on mode m."""
        n = len(KINDS[c])
        if KINDS[c] == "sps" and m in (1, 4):
            return (f"c{c}_m{1 if m == 1 else 3}_ps", "o1")
        i, j = divmod(m - 1, 2) if n == 2 else divmod(m, 2)
        return (f"c{c}_m{i + 1}_ps_{'ul'[j]}", "o1")

    def east(c: int, m: int) -> tuple[str, str]:
        """Coupler port behind column c on mode m (o3 upper, o4 lower; a mirrored module swaps them)."""
        i, j = divmod(m - 1, 2) if len(KINDS[c]) == 2 else divmod(m, 2)
        u = p.modules[f"c{c}_m{i + 1}"]
        return (f"{u.id}_dc", ("o4", "o3")[j] if u.flip else ("o3", "o4")[j])

    R = float(params("bends")["radius"])

    def wire(wid, pts, a, b, name, src) -> None:
        P = np.array(pts, float)
        Q = euler.smooth(P, [R] * (len(P) - 2), p=0.0) if len(P) > 2 else P
        h = [math.degrees(math.atan2(*(P[k + 1] - P[k])[::-1])) for k in (0, len(P) - 2)]
        p.wires.append(Wire(wid, Q, h[0], h[1], R if len(P) > 2 else math.inf, a, b, name, src))

    # ---- mesh links
    for m in range(1, 5):
        y = mode_y[m]
        wire(
            f"lk_12_{m}",
            [(g(cx[1] + xo + d), y), (g(cx[2] - ph), y)],
            (f"c1_m{m}_dc_out", "o4"),
            west(2, m),
            f"Guide, mode {m}, column 1 to 2",
            S_GUIDE,
        )
        for c in range(2, 9):
            wire(
                f"lk_{c}{c + 1}_{m}",
                [(g(cx[c] + x_dc + d), y), (g(cx[c + 1] - ph), y)],
                east(c, m),
                west(c + 1, m),
                f"Guide, mode {m}, column {c} to {c + 1}",
                S_GUIDE,
            )

    for c in (4, 8):  # the two outer guides exist from the couplers of columns 4 and 8 to those of columns 5 and 9
        for m, side in ((0, "upper"), (5, "lower")):
            wire(
                f"lk_{c}{c + 1}_{m}",
                [(g(cx[c] + x_dc + d), mode_y[m]), (g(cx[c + 1] - ph), mode_y[m])],
                east(c, m),
                west(c + 1, m),
                f"Guide, {side} outer guide, column {c} to {c + 1}",
                S_GUIDE,
            )

    # ---- edge guides
    L, fh = g(params("edge")["length"]), dv.flt_half()
    fx = [X(v) for v in pl["filters"]]
    rows = {int(k): v for k, v in ro["edge"].items()}
    for k, use in rows.items():
        y = row_y[k]
        p.edges[k] = (0.0, y)
        p.modes[f"ec_{k:02d}"] = use
        if use == "loopback":
            continue
        for j, x in enumerate(fx):
            p.filters[f"flt_{k:02d}_{j + 1}"] = (x, y)
        wire(
            f"eg_{k:02d}_1",
            [(L, y), (g(fx[0] - fh), y)],
            (f"ec_{k:02d}", "o2"),
            (f"flt_{k:02d}_1", "o1"),
            f"Guide, {ROWNAME[use]}, edge coupler to filter",
            S_GUIDE,
        )
        wire(
            f"eg_{k:02d}_2",
            [(g(fx[0] + fh), y), (g(fx[1] - fh), y)],
            (f"flt_{k:02d}_1", "o2"),
            (f"flt_{k:02d}_2", "o1"),
            f"Guide, {ROWNAME[use]}, between the filter couplers",
            S_GUIDE,
        )
    lx = pl["loops"]["x"]
    xf = g(fx[1] + fh)
    for k in (6, 7, 8, 9):
        wire(
            f"eg_{k:02d}_3",
            [(xf, row_y[k]), (g(cx[1] + xi - d), row_y[k])],
            (f"flt_{k:02d}_2", "o2"),
            (f"c1_m{k - 5}_dc_in", "o2"),
            f"Guide, {ROWNAME[rows[k]]}, filter to the input interferometer",
            S_GUIDE,
        )
    ends = {3: (9, 0), 2: (9, 1), 1: (9, 2), 14: (9, 3), 13: (9, 4), 12: (9, 5), 4: (5, 0), 11: (5, 5)}
    for k, (c, m) in ends.items():
        use = rows[k]
        x = X(pl["loops"]["monitor_x"] if c == 5 else lx[use])
        wire(
            f"lp_{k:02d}",
            [(g(cx[c] + x_dc + d), mode_y[m]), (x, mode_y[m]), (x, row_y[k]), (xf, row_y[k])],
            east(c, m),
            (f"flt_{k:02d}_2", "o2"),
            f"Guide, {ROWNAME[use]}, around the mesh to its filter",
            S_GUIDE,
        )
    x = X(lx["loopback"])
    wire(
        "lp_align",
        [(L, row_y[0]), (x, row_y[0]), (x, row_y[15]), (L, row_y[15])],
        ("ec_00", "o2"),
        ("ec_15", "o2"),
        "Alignment loop around the circuit",
        S_GUIDE,
    )

    # ---- pads, leads, common lines
    pa, st = pl["pads"], pl["stairs"]
    ph2 = float(params("pad")["h"]) / 2
    yp = {"t": Y(pa["y_top"]), "b": Y(pa["y_bottom"])}
    for n in range(1, int(pa["n"]) + 1):
        for side in "tb":
            p.pads[f"pad_{side}{n:02d}"] = (X(float(pa["x0"]) + (n - 1) * float(pa["pitch"])), yp[side])
    ym = Y(st["mirror"])

    def row(k: int, side: str) -> float:
        v = g(Y(st["y0"]) - k * float(st["pitch"]) * s)
        return v if side == "t" else g(2 * ym - v)

    def stairs(n: int, side: str, runs: list) -> list[tuple[float, float]]:
        px, py = p.pads[f"pad_{side}{n:02d}"]
        edge = g(py - ph2) if side == "t" else g(py + ph2)
        xs = [px] + [X(v) for v, _ in runs[1:]]
        pts = [(px, edge)]
        for i, (_, k) in enumerate(runs):
            if k is None:
                continue
            y = row(k, side)
            pts.append((xs[i], y))
            if i + 1 < len(runs):
                pts.append((xs[i + 1], y))
        return pts

    col = 0
    for n, top, bot, runs in pl["leads"]:
        if top == "common":
            col += 1
            xl = g(cx[col] + tab + lw / 2)
            t = [*stairs(n, "t", runs), (xl, row(runs[-1][1], "t"))]
            b = [*stairs(n, "b", runs), (xl, row(runs[-1][1], "b"))]
            p.buses[col] = t + b[::-1]
            p.pad_use[f"pad_t{n:02d}"] = p.pad_use[f"pad_b{n:02d}"] = f"bus_{col}"
            continue
        for side, what in (("t", top), ("b", bot)):
            u, a, how = what.split(".")
            mod = p.modules[u]
            narrow = mod.kind == "mzi_in"
            off = dv.gate_mid(narrow)
            out = float(params("ps")["gate_out_in" if narrow else "gate_out"])
            up = (a == "u") or (a == "s" and not mod.flip)
            ya = mod.xy[1] + {"u": 1, "l": -1, "s": 0}[a] * (arm_in if narrow else arm)
            pts = stairs(n, side, runs)
            if how == "w":
                y = g(ya + (off if up else -off))
                pts += [(pts[-1][0], y), (g(mod.xy[0] - half), y)]
                port = "e1"
            else:
                pts += [(mod.xy[0], pts[-1][1]), (mod.xy[0], g(ya + (out if up else -out)))]
                port = "e2"
            dev = f"{u}_ps" if a == "s" else f"{u}_ps_{a}"
            lid = f"ld_{side}{n:02d}"
            p.leads.append(
                Lead(
                    lid,
                    pts,
                    f"pad_{side}{n:02d}",
                    (dev, port),
                    f"{u}/gate" + ("" if a == "s" else f"_{a}"),
                    mod.col,
                    float(params("lead")["width_in"]) if narrow and how == "w" else None,
                )
            )
            p.pad_use[f"pad_{side}{n:02d}"] = lid
    W, H = chipcfg.active().image_size()
    p.misc = {
        "window": (0.0, 0.0, X(W), Y(0)),
        "text": (pl["text"]["string"], X(pl["text"]["x"]), Y(pl["text"]["y"])),
        "marks": {
            k: [(X(a), Y(d_), X(c), Y(b)) for a, b, c, d_ in v] for k, v in pl["marks"].items()
        },
        "mesh_mid": y0,
        "mode_y": mode_y,
        "row_y": row_y,
        "bus_x": {c: g(x + tab + lw / 2) for c, x in cx.items()},
    }
    return p
