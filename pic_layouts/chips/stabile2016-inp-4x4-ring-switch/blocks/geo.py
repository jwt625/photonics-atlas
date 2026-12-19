"""Chip geometry in GDS um from the picture anchors (config/placement.yaml, px) and the cell sizes (config/cells.yaml, um).

Frame: x_um = x_px s, y_um = (H - y_px) s (scale.yaml). Every point is snapped to the 1 nm grid. Read by the block cells,
guards.py and netlist_gen.py (picture boxes), so the netlist and the layout share one source.

Indices: row i = 1..4 from the top (input i), column j = 1..4 from the left (output j); element (i, j) has its ring
centre at col_x(j) and its input bus at bus_y(i), on the stated 850 um x 250 um lattice [paper: p.2] anchored at the
measured lattice centre. Electrode k = 1..3: 1 over the third-ring / drop-guide coupler, 2 over the two inner couplers,
3 over the input-bus / first-ring coupler [paper: p.2 Fig. 1(c)].

Pads: every pad carries the name of its net; the order of each pad row is read on the drawing, and the assignment of
the electrode pads follows from the planar tracks (one metal layer, no crossing): per column, six tracks leave upward
(row 1 electrode 1 straight up, then five lanes) and six downward (row 4 electrode 3 straight down, then five lanes).
"""

from __future__ import annotations

import math
from functools import cache
from typing import Any

import numpy as np

from pic_layouts.harness import chipcfg

IS = range(1, 5)
JS = range(1, 5)
KS = (1, 2, 3)

# lane n (1 = nearest the column centre) -> (row, electrode); up lanes go to the upper pads, down lanes to the lower
UP_LANES = {1: (1, 2), 2: (1, 3), 3: (2, 1), 4: (2, 2), 5: (2, 3)}
DOWN_LANES = {1: (4, 2), 2: (4, 1), 3: (3, 3), 4: (3, 2), 5: (3, 1)}
DIRECT_TOP = (1, 1)
DIRECT_BOT = (4, 3)

# pad rows, west to east (right column north to south); T<j>d / B<j>d = straight track of column j, T<j>l<n> / B<j>l<n> =
# lane n of column j [measured: track ends and planar order on Fig. 2(a)]
TOP1 = ["soa_out4", "pin_tap4", "soa_out3", "pin_tap3", "soa_out2", "soa_out1", "pin_tap1", "soa_in2",
        "T1d", "T1l2", "T1l3", "T1l5", "T2d", "T2l2", "T2l3", "T2l5", "T3d", "T3l2", "T3l3", "T3l5", "T4d", "T4l2"]
TOP2 = ["pin_tap2", "soa_in1", "T1l1", "T1l4", "T2l1", "T2l4", "T3l1", "T3l4", "T4l1"]
RIGHT = ["T4l3", "T4l4", "T4l5", "pin_row1", "pin_row2", "pin_row3", "pin_row4", "B4l5"]
BOT1 = ["soa_in4", "pin_cal1a", "pin_cal1b", "pin_cal2b", "pin_cal3a", "B1d", "B1l1", "B1l3", "B1l4", "B2d", "B2l1",
        "B2l3", "B2l4", "B3d", "B3l1", "B3l3", "B3l4", "pin_cal4a", "pin_cal4b", "B4l1", "B4l2", "B4l4"]
BOT2 = ["soa_in3", "pin_cal2a", "pin_cal3b", "B1l2", "B1l5", "B2l2", "B2l5", "B3l2", "B3l5", "B4d", "B4l3"]
CAL_ROUTE = {f"pin_cal{j}{s}": f"A{2 * j - (s == 'a')}" for j in JS for s in "ab"}


@cache
def raw() -> dict[str, Any]:
    return chipcfg.active().load("placement.yaml")


@cache
def cells() -> dict[str, Any]:
    return chipcfg.active().load("cells.yaml")


def cp(section: str) -> dict[str, Any]:
    return dict(cells()[section])


def s() -> float:
    return float(chipcfg.active().um_per_px())


def snap(p) -> np.ndarray:
    return np.round(np.asarray(p, float), 3)


def P(x: float, y: float) -> np.ndarray:
    """Picture px -> GDS um (snapped)."""
    return snap(chipcfg.active().frame.px_to_um(float(x), float(y)))


def X(x: float) -> float:
    return float(P(x, 0.0)[0])


def Y(y: float) -> float:
    return float(P(0.0, y)[1])


def box_px(b) -> tuple[float, float, float, float]:
    """[x0, y0, x1, y1] px -> (x0, y0, x1, y1) um, y0 < y1."""
    a, c = P(b[0], b[3]), P(b[2], b[1])
    return float(a[0]), float(a[1]), float(c[0]), float(c[1])


def wg() -> float:
    return float(cp("waveguide")["width_um"])


# ------------------------------------------------------------------ lattice
def col_x(j: int) -> float:
    return float(np.round(X(raw()["lattice"]["x0"]) + 850.0 * (j - 2.5), 3))


def bus_y(i: int) -> float:
    return float(np.round(Y(raw()["lattice"]["y0"]) - 250.0 * (i - 2.5), 3))


def ring() -> dict[str, float]:
    return {k: float(v) for k, v in cp("ring").items()}


def x_bus(j: int) -> float:
    """x of the vertical output bus of column j."""
    return float(np.round(col_x(j) + ring()["drop_x_um"], 3))


def ring_geom() -> dict[str, Any]:
    """Element geometry in element coordinates (x from the ring centre, y up from the bus): half straight, bend
    centres, arm end and coupler positions of each ring, drop-guide and turn guides."""
    r, R = ring(), float(cp("wgm")["radius_um"])
    w = wg()
    end = r["end_pitch_um"]
    half = r["coupler_um"] / 2 + r["sbend_um"] + r["taper_um"]
    # arm ends: bus 0, ring k lower 4 + 44 (k - 1), upper +40; drop guide b at 136, return guide a at 176
    lo = [end + (2 * R + end) * (k - 1) for k in KS]
    hi = [v + 2 * R for v in lo]
    yb = hi[-1] + end
    # couplers: the bus and the drop guide are straight; the bus / ring 1 and ring 3 / drop couplers move the ring arm
    # the whole way, the ring / ring couplers move both arms half way
    so, si = w + r["gap_outer_um"], w + r["gap_inner_um"]
    c_lo = [so, lo[1] - (end - si) / 2, lo[2] - (end - si) / 2]
    c_hi = [hi[0] + (end - si) / 2, hi[1] + (end - si) / 2, yb - so]
    return {"half": half, "R": R, "lo": lo, "hi": hi, "c_lo": c_lo, "c_hi": c_hi, "yb": yb, "ya": yb + 2 * R,
            "circ": 4 * half + 2 * math.pi * R}


def ring_port(i: int, j: int, p: str) -> np.ndarray:
    """Absolute position of an optical port of the ring device of element (i, j) (o1 bus west, o2 bus east, o3 drop
    out, o4 drop in)."""
    g, r = ring_geom(), ring()
    R = g["R"]
    loc = {"o1": (r["bus_west_um"], 0.0), "o2": (r["drop_x_um"] - r["crossing_arm_um"], 0.0),
           "o3": (r["out_x_um"], g["yb"] + R) if i == 1 else (r["drop_x_um"], g["ya"] + R),
           "o4": (r["drop_x_um"], g["yb"] - R)}[p]
    return snap((col_x(j) + loc[0], bus_y(i) + loc[1]))


def cal() -> dict[str, float]:
    """Calibration circuit parameters (um, x from the column centre, y up from its drop guide)."""
    c, S = raw()["cal"], s()
    return {"xw": float(np.round(float(c["west_out_dx"]) * S, 3)), "xe": float(np.round(float(c["east_out_dx"]) * S, 3)),
            "xh": float(np.round(float(c["hook_dx"]) * S, 3)), "yk": float(np.round(-(float(c["hook_y"]) - float(c["drop_y"])) * S, 3)),
            "xk": float(np.round(float(c["hook_end_dx"]) * S, 3))}


def cal_origin(j: int) -> np.ndarray:
    return snap((col_x(j), Y(float(raw()["cal"]["drop_y"]))))


def cal_port(j: int, p: str) -> np.ndarray:
    """Absolute position of a port of calibration circuit j (o1 input from the bus, o2 west / drop, o3 east / through,
    o4 hook end)."""
    c, r = cal(), ring()
    R = float(cp("wgm")["radius_um"])
    loc = {"o1": (r["drop_x_um"], 88.0 + R), "o2": (c["xw"], -R), "o3": (c["xe"], 48.0 - R), "o4": (c["xk"], c["yk"])}[p]
    o = cal_origin(j)
    return snap((o[0] + loc[0], o[1] + loc[1]))


def cross_port(i: int, j: int, p: str) -> np.ndarray:
    a = ring()["crossing_arm_um"]
    d = {"o1": (-a, 0.0), "o2": (0.0, a), "o3": (a, 0.0), "o4": (0.0, -a)}[p]
    return snap((x_bus(j) + d[0], bus_y(i) + d[1]))


# ------------------------------------------------------------------ electrodes and lanes
def electrode(k: int) -> tuple[float, float]:
    e = cp("electrode")[f"e{k}"]
    return float(e[0]), float(e[1])


def strip_dy(k: int) -> float:
    return float(cp("electrode")["strip"][f"e{k}"])


def lane_dx_px(j: int) -> list[float]:
    e = raw()["electrodes"]
    return [float(v) for v in (e["lanes_col4"] if j == 4 else e["lanes"])]


def lane_x(j: int, n: int) -> float:
    return float(np.round(col_x(j) + lane_dx_px(j)[n - 1] * s(), 3))


def track(name: str) -> tuple[str, int, int] | None:
    """T<j>d / T<j>l<n> / B<j>d / B<j>l<n> -> (side, column, lane; 0 = straight), else None."""
    if name[0] in "TB" and name[1].isdigit():
        return name[0], int(name[1]), 0 if name[2] == "d" else int(name[3])
    return None


def track_net(name: str) -> str:
    """Net name of a pad / track (sw<i><j>_e<k> for electrode tracks)."""
    t = track(name)
    if t is None:
        return name
    side, j, n = t
    i, k = (DIRECT_TOP if n == 0 else UP_LANES[n]) if side == "T" else (DIRECT_BOT if n == 0 else DOWN_LANES[n])
    return f"sw{i}{j}_e{k}"


@cache
def pads() -> list[dict[str, Any]]:
    """Every pad: net, row, centre and box (px), start of its track (px)."""
    p = raw()["pads"]
    hw = float(p["w"]) / 2
    m = float(cp("pad")["margin_um"]) / s()
    out = []
    for row, names in (("top1", TOP1), ("top2", TOP2), ("bot1", BOT1), ("bot2", BOT2)):
        y0, y1 = (float(v) for v in p[row]["y"])
        xs = [float(v) for v in p[row]["x"]]
        if len(xs) != len(names):
            raise ValueError(f"placement pads.{row}: {len(xs)} pads, {len(names)} names")
        lx = [float(v) for v in p[f"{row}_lead_x"]] if f"{row}_lead_x" in p else xs
        for x, nm, x_lead in zip(xs, names, lx, strict=True):
            ys = y1 - m if row.startswith("top") else y0 + m
            out.append({"net": track_net(nm), "name": nm, "row": row, "c": (x, (y0 + y1) / 2), "box": [x - hw, y0, x + hw, y1],
                        "start": (x_lead, ys)})
    for (y0, y1), nm in zip(p["right"]["y"], RIGHT, strict=True):
        # plain pads (electrode tracks) and the narrower PIN pads (through-port photodiodes) [measured, placement.yaml]
        pin = nm.startswith("pin_row")
        x0, x1 = (float(v) for v in p["right"]["x_pin" if pin else "x"])
        out.append({"net": track_net(nm), "name": nm, "row": "right", "cell": "right_pin" if pin else "right",
                    "c": ((x0 + x1) / 2, (y0 + y1) / 2), "box": [x0, float(y0), x1, float(y1)], "start": (x0 + m, (y0 + y1) / 2)})
    return out


def pad_of(net: str) -> dict[str, Any]:
    return next(p for p in pads() if p["net"] == net)


def fillet_px(pts, r: float, n: int = 12) -> list[tuple[float, float]]:
    """Corner polyline (px) with a circular fillet of radius r at every inner corner (shortened where a run is short)."""
    P = [np.array(p, float) for p in pts]
    out = [P[0]]
    for k in range(1, len(P) - 1):
        u, v = P[k] - P[k - 1], P[k + 1] - P[k]
        lu, lv = float(np.hypot(*u)), float(np.hypot(*v))
        u, v = u / lu, v / lv
        th = math.acos(max(-1.0, min(1.0, float(u @ v))))
        if th < 1e-6:
            out.append(P[k])
            continue
        T = min(r * math.tan(th / 2), 0.49 * lu, 0.49 * lv)
        rr = T / math.tan(th / 2)
        A = P[k] - T * u
        cr = u[0] * v[1] - u[1] * v[0]
        nrm = np.array([-u[1], u[0]]) * (1 if cr > 0 else -1)
        Q = A + rr * nrm
        a0 = math.atan2(*(A - Q)[::-1])
        sw = th * (1 if cr > 0 else -1)
        out += [Q + rr * np.array([math.cos(a0 + sw * t), math.sin(a0 + sw * t)]) for t in np.linspace(0.0, 1.0, n)]
    out.append(P[-1])
    return [(float(x), float(y)) for x, y in out]


def electrode_track_px(name: str) -> list[tuple[float, float]]:
    """Centre line (px) of an electrode track, from its pad to 2 um inside its electrode."""
    side, j, n = track(name)  # type: ignore[misc]
    pd = next(p for p in pads() if p["name"] == name)
    e = raw()["electrodes"]
    i, k = (DIRECT_TOP if n == 0 else UP_LANES[n]) if side == "T" else (DIRECT_BOT if n == 0 else DOWN_LANES[n])
    S = s()
    cx = (col_x(j) - X(0.0)) / S  # column centre, px
    by = float(raw()["lattice"]["y0"]) + 250.0 / S * (i - 2.5)  # bus, px
    inside = 2.0 / S
    if n == 0:
        x_t = cx + float(e["direct_top" if side == "T" else "direct_bot"])
        e0, e1 = electrode(k)
        end = [(x_t, by - (e1 - 2.0) / S)] if side == "T" else [(x_t, by - (e0 + 2.0) / S)]
        lane_pts = end
    else:
        x_t = cx + lane_dx_px(j)[n - 1]
        ys = by - strip_dy(k) / S
        x_e = cx + (float(cp("electrode")["length_um"]) / 2) / S - inside
        lane_pts = [(x_t, ys), (x_e, ys)]
    if pd["row"] == "right":
        # a feeder track of its own beside the pads (placement pads.right.feeder_x) instead of the lane, else the lane
        xf = float(raw()["pads"]["right"].get("feeder_x", {}).get(name, x_t))
        return [pd["start"], (xf, pd["start"][1]), (xf, lane_pts[0][1]), *lane_pts[1:]]
    f = e["fan_tracks"][name]
    pts = [(float(x), float(y)) for x, y in f["pts"]]
    x0 = pd["start"][0]
    if abs(pts[0][0] - x0) > 0.05 or abs(pts[1][0] - x0) > 0.05 or abs(pts[2][0] - x_t) > 0.05 or abs(pts[3][0] - x_t) > 0.05:
        raise ValueError(f"placement electrodes.fan_tracks.{name}: ends {pts[0][0]} / {pts[-1][0]} px, pad lead {x0} / lane {x_t:.2f} px")
    return [pd["start"], *fillet_px(pts, float(f["r"])), *lane_pts]


# ------------------------------------------------------------------ io
def soa_centre_x() -> float:
    a, b = (float(v) for v in raw()["io"]["soa_x"])
    return X((a + b) / 2)


def out_y(j: int) -> float:
    return Y(float(raw()["io"]["out_y"][j - 1]))


def die_west() -> float:
    return X(float(raw()["io"]["die_west"]))


def tap_y(j: int) -> float:
    """Centre line of the tap guide of output j (above the output line)."""
    t = cp("tap")
    return float(np.round(out_y(j) + wg() + float(t["gap_um"]), 3))


# ------------------------------------------------------------------ photodiodes
def pin_place(name: str) -> tuple[np.ndarray, float]:
    """(arrow tip um, heading deg) of a photodiode."""
    r = raw()
    if name.startswith("pin_row"):
        i = int(name[-1])
        return P(r["right_pins"]["x"], r["right_pins"]["y"][i - 1]), 0.0
    if name.startswith("pin_tap"):
        j = int(name[-1])
        a = r["taps"]["arrow"][j - 1]
        return P(a[0], a[1]), (180.0 if j == 4 else 0.0)  # tap 4 arrow points west [measured: Fig. 2(a) 16x]
    pts = r["cal"]["routes"][CAL_ROUTE[name]]
    return P(*pts[-1]), 270.0


def pin_contact(name: str) -> np.ndarray:
    """Centre of the photodiode contact (and of its active box)."""
    tip, h = pin_place(name)
    p = cp("pin")
    d = float(p["stub_um"]) + float(p["active_um"][0]) / 2
    a = math.radians(h)
    return snap(tip + d * np.array([math.cos(a), math.sin(a)]))
